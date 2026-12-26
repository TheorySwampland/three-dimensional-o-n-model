# 未动盒内的两组端点不能同时失去交叉响应

**研究推导，待复核。** 在[真实余图的未动盒](packet.md#设置及结论)中，将两组非负场从正交转到同向。用两个背景的点态比较控制整个混合压强。本页只需要原图在正场下真实的一次响应，不用假定余图随改边单调。

## 两组场

先取任意有限零场铁磁球面图，固定有限整数 $N\ge3$，记其律为 $\lambda$。写 $X,Y$ 为正交实轴，$f,g$ 为非负窗，$M_i(H)$ 表在实向量场 $H$ 下的自旋均值。记
$$
           P_\lambda(f)=\log\lambda(e^{X_f}),\qquad
           V_\lambda(f,g)=\lambda(X_f X_g).
$$
则
$$
 \boxed{\quad
      |P_\lambda(f+g)-P_\lambda(f)-P_\lambda(g)|
               \le C\sqrt{(\|f\|_1+\|g\|_1)V_\lambda(f,g)} .
      \quad}                                                        \tag{1}
$$
半径改变时将其吸收进边强和两窗，只在单位球面上计算。由[同一横向探针 (5)](../../continuity/probe-field.md#二同时加探针)，从零背景改为 $fX$，以 $gY$ 作横向探针，得到
$$
  |\log\lambda(e^{X_f+Y_g})-P_\lambda(f)-P_\lambda(g)|
                                \le\sqrt{\|g\|_1 V_\lambda(f,g)} .
$$
为转动角度，写
$$
    H_\theta=fX+g(\cos\theta\,X+\sin\theta\,Y),
       \qquad C_\theta=f^\mathsf T K_{H_\theta} g ,
$$
其中 $K$ 是再一根垂直轴的二点。沿场腿抽取末腿，$M_i(H_\theta)=(K_{H_\theta}H_\theta)_i$。故 $\theta$ 处对数增压的导数为 $-\sin\theta\, C_\theta$，并有
$$
    \sin\theta\, C_\theta
       =\sum_i f_i Y\cdot \big(M_i(H_\theta)-M_i(fX)\big)
                  \le \sqrt{C_\theta f^\mathsf T K_{fX}g}.
$$
最后一步用[两背景比较 (2)](../../continuity/probe-field.md#一只留一个方向的两端比较)后作 Cauchy。因 $K_{fX}f\le K_0 f$ 逐点成立，见该文 (3) 在零背景、探针轴取 $X$ 的情形，得到
$$
          \sin^2\theta\,C_\theta\le V_\lambda(f,g).
$$
另一方面 $\sin\theta\, C_\theta\le\|f\|_1$。取两界的几何平均，对 $0\le\theta\le\pi/2$ 积分，$(\sin\theta)^{-1/2}$ 可积，得到 (1)。

## 一次响应的必要条件

现在用[未动盒](packet.md#设置及结论)的 $\pi,\lambda$。$f,g$ 支在 $Q_L$，$0\le f,g\le1$。令
$$
             W=\sum_i g_i X\cdot M_i^\pi(fX).
$$
对任意 $0<t\le C_0$，
$$
   t W\le \tfrac12 t^2 V_\pi(g,g)
          +C_{C_0}\left(L\log^2(2+L)
                    +\sqrt{(\|f\|_1+\|g\|_1)V_\lambda(f,g)}\right).
                                                                    \tag{2}
$$
由凸性，左边至多 $P_\pi(f+tg)-P_\pi(f)$。在 $\pi$ 和 $\lambda$ 间应用[内外压强差 (4)](packet.md#内外压强差)于 $f+tg,f,tg$，对 $\lambda$ 用 (1)，再把 $P_\lambda(tg)$ 换回 $P_\pi(tg)$ 并用磁窗次高斯界，即得 (2)。

## 许多短匹配

取 $m$ 对格点 $x_i,y_i\in Q_L$，每组内部互异，记 $f=\sum_i\mathbf1_{x_i}$，$g=\sum_i\mathbf1_{y_i}$，置
$$
 \begin{aligned}
        d &=\min_i V_\pi(x_i,y_i),\\
        B &=1+\max_i\left[V_\pi(y_i,f)+V_\pi(y_i,g)\right].
 \end{aligned}
$$
则
$$
 \boxed{\qquad
        \frac{m d^4}{B^3}
          \le C\left(L\log^2(2+L)
                    +\sqrt{m V_\lambda(f,g)}\right).
        \qquad}                                                     \tag{3}
$$
为证，在 $\pi$ 上比较 $fX$ 与 $\mathbf1_{x_i}X$。写 $u_i=X\cdot M_{y_i}^\pi(fX)$，单点场的对应响应为 $\tilde u_i$。由[两背景比较 (2)](../../continuity/probe-field.md#一只留一个方向的两端比较)，
$$
       c\,V_\pi(x_i,y_i)\le \tilde u_i
               \le u_i+\sqrt{u_i(K_{\mathbf1_{x_i}X}f)_{y_i}}
               \le C\sqrt{u_i B}.
$$
第一步将单点场的指数展开，仅在分子保留一次项，分母至多 $e$。最后一步用 $0\le u_i\le1$，以及单点倾斜下垂直核逐项至多是零场的 $e^2$ 倍。后者可固定除垂直轴外的全部投影，在该轴符号上用零场 Ising 二点的非负性，再比较有界密度。所需不等式先用于周期盒再取限。

于是 $W\ge c m d^2/B$，而 $V_\pi(g,g)\le m B$，$V_\pi(g,g)\ge m/N$。在 (2) 取 $t=W/V_\pi(g,g)\le N$，即得 (3)。特别，若 $x_i,y_i$ 沿一条格轴相距至多 $s$，则[盒面收缩判据](../../continuity/cut.md#切面)及轴向反射给 $d\gtrsim(1+s)^{-2}$。若所有 $V_\lambda(x_i,y_j)\le L^{-12}$，就必须有
$$
                   m\lesssim B^3 (1+s)^8 L\log^2(2+L).              \tag{4}
$$
这里限制的是**全部交叉对**，只知道 $m$ 对短匹配自身的余图值很小还不够。
