# 等方差星图的两个独立正源

沿用[积和式导数](radial-sign.md)的 $M=M(A)$、$Q_A$。对第一变量作极化，记
$$
  Q_A(U,W)=\tfrac12\big[Q_A(U+W)-Q_A(U)-Q_A(W)\big],\qquad
  Q_A(U)=Q_A(U,U).
$$
固定任意实 $\alpha\ge1$、$\sigma>0$，取任意阶数的
$A=\mathbf1\mathbf1^\top+\sigma I$。本页证明，对任意逐项非负的 $d,f$，
$$
 \boxed{\qquad
     Q_A(Ad,Af)\ \succeq\
         (1+1/\alpha)\sigma^2 M\operatorname{diag}(d_i f_i) M .
 \qquad}                                                             \tag{1}
$$
矩阵按半正定序比较，测试列可以任意变号。这里两个源可以不同，也不要求为公共方向。这与[单个公共源](radial-star.md)的范围互补。

写 $c=1+1/\alpha$，$u_i=Ae_i=\mathbf1+\sigma e_i$，$r_i=M e_i$。只须证明
$$
 \begin{aligned}
             Q_A(u_i)&\succeq c\sigma^2 r_i r_i^\top,\\
       Q_A(e_i-e_j)&\preceq c(r_i r_i^\top+r_j r_j^\top)
                                             \qquad(i\ne j).          \tag{2}
 \end{aligned}
$$
事实上 $2Q_A(u_i,u_j)=Q_A(u_i)+Q_A(u_j)-\sigma^2 Q_A(e_i-e_j)$ 逐对半正定，即得 (1)。一阶矩阵时第一式可直接计算。下文假设阶数 $n\ge2$。

## 删标时的 Schur 补

记 $M_{-S}$ 为删去指标集合 $S$ 后的积和式对数导数，按零补回全矩阵。对任意 $S$，
$$
 M_{-S}\succeq M-M_{\cdot S}(M_{SS})^{-1}M_{S\cdot}.                  \tag{3}
$$
先删一标 $i$。按[新增点的 Schur 补](../dimer-hit/cubic/minor.md#一阶余子式的-schur-补)，右端在剩余行上的限制正是
$$
         M_{-i}-\frac{M_{ii}}{\alpha}Q_{A_{-i}}(\mathbf1).
$$
这里用了 $A_{ji}=1$ 于 $j\ne i$。由[同方差组内零和与公共方向](radial-star.md#组内零和方向)，末项中 $Q$ 半正定。$M$ 的正定性亦可直接见于[星图公式 (3)](radial-star.md#径向随机变量)，因每个对角修正 $h_i$ 为正。连续应用单点结论得到 (3)，因为 Schur 补的二次型是将被消去坐标自由取值后的最小值，故保序。

设 $a=\alpha\sigma$。简写
$$
        M=D I+o\,\mathbf1\mathbf1^\top,\qquad
            d_*=D+o=M_{ii},\qquad R=D+n o=(M\mathbf1)_i .
$$
由各行齐次性，$\sigma d_*+R=1$。取星图径向律
$$
    \mu_s(dz)\propto z^{\alpha-1}e^{-z}(z+a)^s\,dz,\qquad
              l=1/(z+a),\quad p=z l .
$$
不带下标的 $\mu$ 即 $\mu_n$。同一星图公式给出
$$
   R=\mu(p),\qquad o=\mu(z l^2),\qquad
   D=\alpha\mu(l)-o=(\alpha-1)\mu(l)+a\mu(l^2)>0.                      \tag{4}
$$

## 一个端点

先写 $Q_0=Q_A(\mathbf1)$。沿 $e_i e_i^\top$ 微分 $M$，积和式关于该对角元仿射，给出
$$
        \partial_{e_i e_i^\top}M=d_*(M_{-i}-M)\succeq - r_i r_i^\top.
$$
置 $E_i=e_i e_i^\top$。将正对角合同 $(I+tE_i)A(I+tE_i)$ 在零处求导。由 $M$ 作逆合同，得到
$$
 \partial_{e_i\mathbf1^\top+\mathbf1 e_i^\top}M
           =-E_iM-ME_i-2\sigma\partial_{e_i e_i^\top}M.
$$
展开 $Q_A(u_i)$ 后代入上两式，
$$
 \begin{aligned}
 Q_A(u_i)-c\sigma^2 r_i r_i^\top
      &\succeq Q_0+\sigma(b_i r_i^\top+r_i b_i^\top),\\
 b_i&=e_i+(R/\alpha)\mathbf1-\sigma r_i
     =\xi r_i+\eta\mathbf1,\\
 \xi&=1/D-\sigma>0,\qquad \eta=R/\alpha-o/D .
 \end{aligned}                                                        \tag{5}
$$
配方后第二项不小于 $-\sigma\eta^2\mathbf1\mathbf1^\top/(2\xi)$。$Q_0$ 半正定且有常数方向的特征值 $\theta$，所以只需
$$
                     \sigma\eta^2/(2\xi)\le\theta/n .                \tag{6}
$$

### 径向矩的估计

首先
$$
                  0\le\alpha o-RD\le R o .                            \tag{7}
$$
上界来自 $\alpha o-RD=Ro-\alpha a\operatorname{Var}_\mu(l)$。由 (4) 和 $R=\alpha\mu(l)+(n-1)o$，有
$$
      a(n-1)(\alpha o-RD)=aR^2-\alpha\operatorname{Cov}_\mu(z,p).
$$
具体地，$\mu(z)=\alpha+nR$，$\mu(zp)=\mu(z)-aR$，代入可核对。令 $m_-=\mu_{n-1}(z)$，则 $R=m_-/(a+m_-)$ 且
$\operatorname{Cov}_\mu(z,p)=a\operatorname{Var}_{\mu_{n-1}}(z)/(a+m_-)^2$。由[共同方向证明中的方差界](radial-star.md#同时平移全部叶点)，对每个整数 $s\ge0$ 有
$\operatorname{Var}_{\mu_s}(z)\le\mu_s(z)^2/\alpha$。这证明下界。

由 $1-\sigma D=R+\sigma o\ge no$，(7) 给
$$
 \frac{\sigma\eta^2}{2\xi}
    \le \frac{\sigma R^2o^2}{2\alpha^2 D(1-\sigma D)}
    \le \frac{R^2}{2\alpha^2 n}\frac{\sigma o}{D}
    \le \frac{R^2}{2\alpha^2 n}\left(1+\frac{(n-2)R}{\alpha}\right).
                                                                         \tag{8}
$$
最后一步用 $D\ge a\mu(l^2)$，故 $\sigma o/D\le\mu_{n-2}(z)/\alpha$。而 $\mu_{n-2}(z)=\alpha+(n-2)\mu_{n-2}(p)$，后者的 $p$ 均值由密度比比较不超过 $R$。

[共同方向](radial-star.md#同时平移全部叶点)的活动集大小在给定 $z$ 后是参数 $(n,p)$ 的二项变量。由其方差表达式，
$$
  \frac{\theta}{R^2} = c+(n-1)
                 \left(\frac1\alpha-\frac{\operatorname{Var}_\mu(p)}{R^2}
                 \right).
$$
令 $m=\mu_{n-2}(z)$，$v=\operatorname{Var}_{\mu_{n-2}} z$。两次加回标记给出
$$
 R=\frac{m(a+m)+v}{(a+m)^2+v}\le c\,\frac{m}{a+m},
 \qquad
 \frac{\operatorname{Var}_\mu(p)}{R^2}
       =\frac{a^2 v}{[m(a+m)+v]^2}
       \le\frac{a^2}{\alpha(a+m)^2}.
$$
两式均只用 $v\le m^2/\alpha$。所以括号内差至少为 $m/(\alpha(a+m))\ge R/(\alpha+1)$。将 $\theta/R^2\ge c+(n-1)R/(\alpha+1)$ 与 (8) 比较，因 $2\alpha^3\ge\alpha+1$，得到 (6) 及 (2) 第一式。

## 两个端点之差

固定 $i\ne j$，置 $v=e_i-e_j$，$S=\{i,j\}$。写 $\mathcal P(A)=\operatorname{per}_\alpha A$。将第 $i,j$ 两行代表的高斯变量替换为一行 $X_j-X_i$，保持其余行，记对应的线性映射为 $L$。有恒等式
$$
 \partial_{vv^\top}\mathcal P(A)
     =(\alpha-1)\big(\mathcal P(A_{-i})+\mathcal P(A_{-j})\big)
                                  +\mathcal P(L A L^\top).          \tag{9}
$$
在整数分量时，对单点因子 $|X_x|^2/2$ 的乘积高斯分部。第 $i,j$ 两因子受到的作用为
$\alpha(|X_i|^2+|X_j|^2)/2-X_i\cdot X_j$，给出 (9)。固定矩阵后，两边为 $\alpha$ 的多项式，故对实 $\alpha$ 仍成立。这条恒等式在一般正定 $A$ 上成立，可以先沿任意 $ww^\top$ 再微分，然后才代入本页的等方差矩阵。

此时 $L A L^\top$ 是 $A_{-S}$ 与标量 $2\sigma$ 的直和。记 $P=\mu_{n-2}((z+a)^2)$，故
$$
       \mathcal P(A_{-S})/\mathcal P(A)=1/P,\qquad
       d_*=\alpha(m+a)/P,\quad o=m/P .
$$
只在本节令 $m=\mu_{n-2}(z)$。取任意实列 $w$，置 $v_i'=r_i^\top w$，$v_j'=r_j^\top w$。沿 $ww^\top$ 求 (9) 两边除以 $\mathcal P(A)$ 的导数，利用 $Q$ 定义，得

$$
\begin{aligned}
 &w^\top\left[c(r_i r_i^\top+r_j r_j^\top)-Q_A(v)\right]w\\
 &\quad=\frac{(\alpha-1)d_*}{\alpha}
               w^\top(M_{-i}+M_{-j}-2M)w
     +\frac{2a}{P}w^\top(M_{-S}-M)w
     +\frac{\alpha}{P}(w_i-w_j)^2\\
 &\qquad\quad
       +c\left[(v_i')^2+(v_j')^2\right]-(v_i'-v_j')^2/\alpha .
\end{aligned}
$$
直和块微分只涉及两个主块，因为跨块的置换至少有两条跨块弧。用 (3) 分别消去 $i$、$j$ 及 $S$，再用 $v_i'-v_j'=D(w_i-w_j)$，上式不小于
$$
 \left(\frac1\alpha-\frac{a}{P(d_*+o)}\right)(v_i'+v_j')^2
           +\frac{\alpha-aD}{P D^2}(v_i'-v_j')^2 .
$$
两系数非负，因 $P(d_*+o)=\alpha a+(\alpha+1)m$，且 $D\le d_*\le\alpha/a$。这就证明 (2) 第二式，进而得到 (1)。

此页使用了等方差假设。特别在最后一节，只有两个端点到其余叶点的协方差相同，差变量才与其余行独立。若叶点方差不同，所需的极化方向为 $\sigma_i e_i-\sigma_j e_j$，合并后还会留下公共随机分量。
