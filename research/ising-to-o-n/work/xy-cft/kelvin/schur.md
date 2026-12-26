# 删点重算与正源最优预测不能逐点交换

**有限图反例，研究推导待复核。** 对任意零场有限铁磁 XY 图，记 $G$ 为点积二点，$G^{V\setminus x}$ 为删去一点 $x$ 后在余图重算的自由二点。在余点上记
$$
                S_x=G_{-x,-x}-G_{-x,x}G_{x,-x}.
$$
存在一张五点图，使
$$
                 S_x\not\preceq G^{V\setminus x}.                    \tag{1}
$$
把 $x$ 固定在第一轴，左侧就是余图在非负同向场下的纵向协方差加横向二点。即便最后只想读非负磁窗，先把其余几个点作线性预测后也会遇到同一障碍。

具体地，定义
$$
   L(G,w;A)=\min_{h\ge0,\,\operatorname{supp}h\subseteq A}
                                   G(w-h,w-h).
$$
可取非负 $w$ 和与其支撑不交的 $A$，$x\notin A\cup\operatorname{supp}w$，使
$$
       L(G,w;A\cup\{x\})>L(G^{V\setminus x},w;A).                   \tag{2}
$$
把两边的极小化都改成允许任意实系数仍然成立。这没有否定直接比较 $L(G,w;A\cup\{x\})$ 与 $G^{V\setminus(A\cup\{x\})}(w,w)$ 的可能，也没有否定[实源分区](bond.md)。

## 在四点环消去两个坐标

从[四点环的角导数反例](../../infrared/sharpness/square-signed.md)取 $0,1,2,3$ 依次构成的环，边强为 $9,1,9,9$。用 $G^0,\langle\cdot\rangle_0$ 表该环读数，$z_j=e^{\mathrm i\theta_j}$，$C_{ij}=\operatorname{Re}(z_i\bar z_j)$，$Z_f=\sum f_j z_j$。取
$$
  w=\delta_1+\delta_2,\qquad A=\{0,3\},\qquad
  u=\frac{G^0_{01}+G^0_{02}}{1+G^0_{03}},\qquad
     f=w-u(\delta_0+\delta_3).
$$
由反射对称性，$G^0(f,i)=0$ 对 $i=0,3$ 均成立。$u>0$，故 $G^0(f,f)=L(G^0,w;A)$ 也给无符号限制时的最小值。这里
$$
       \boxed{\qquad
           \operatorname{Cov}_0(C_{03},|Z_f|^2)>8\cdot10^{-6}.
              \qquad}                                               \tag{3}
$$
给出与所引整数算法直接相接的证书。用该页的四张 $M=96$ 截断整数表及函数 $p(i,j,d)$，置 $Z=p(0,0),\ c=p(0,3)$，再算

~~~python
U = p(0,1) + p(0,2)
V = Z + c
v = [-U, V, V, -U]
terms = [(i, j, v[i]*v[j]*(1+(i<j)))
         for i in range(4) for j in range(i,4)]
D = sum(t*p(i,j) for i,j,t in terms)
E = sum(t*(p(i,j,1)+p(i,j,-1)) for i,j,t in terms)
assert 95*V < 100*U < 96*V
assert 17*Z**2*V**2 < 10**6*(Z*E-2*c*D) < 18*Z**2*V**2
~~~

截断协方差恰为 $(ZE-2cD)/(2Z^2V^2)$，其中 $u$ 同时用 $U/V$ 近似。按原证书的逐边余项，绝对值不超过一的读数误差小于 $2\cdot 10^{-40}$。分母 $1+G^0_{03}$ 至少为一，故 $|u-U/V|\le 10^{-38}$，代回有限个二点与四点的线性组合，总误差小于 $10^{-34}$。这给出 (3)。

## 加一个弱接点

新点 $x$ 仅接 $0,3$，两边强度均为 $\lambda>0$。记全图核为 $G^\lambda$。积分掉 $x$ 后，对原环的权为
$$
     I_0(\lambda |z_0+z_3|)
          =1+\tfrac{\lambda^2}2(1+C_{03})+O(\lambda^4).
$$
故
$$
 \begin{aligned}
 G^\lambda(f,f)&=G^0(f,f)
    +\tfrac{\lambda^2}2\operatorname{Cov}_0(C_{03},|Z_f|^2)
    +O(\lambda^4),\\
 G^\lambda(f,i)&=O(\lambda^2)\qquad (i=0,3),\\
 G^\lambda(f,x)&=\tfrac{\lambda}2G^0(f,\delta_0+\delta_3)
                         +O(\lambda^3)=O(\lambda^3).
 \end{aligned}
$$
最后一式由 $I_1(t)=t/2+O(t^3)$。在 $A\cup\{x\}$ 上，$G^\lambda$ 的主块从 $\lambda=0$ 起一致正定，因零场律满支撑。因而从 $f$ 出发再对这三处作任意有号线性消元，最多只减 $O(\lambda^4)$。由 (3)，取充分小的 $\lambda$ 即得 (2)，而只消去 $x$ 给 (1)。本例使用非均匀权与强边，未说明三维临界等强格图上必有同样现象。
