# 任意截面上的局部似然梯度

在最近邻单位球面模型上，端面似然可沿任意形状的嵌套区域向前读取。本页用一步条件相对熵控制相邻截面上的梯度，求和后只需给出最后一个区域上的总相对熵。关键是用条件密度本身控制大值部分，去掉[整层估计](fisher.md)中的体积余项。

## 一　两个相邻的条件相对熵

设 $P,Q$ 为 $(U,X,Y)$ 上的两份概率律，$X$ 为有限点集 $S$ 上的单位球面自旋，$N\ge 2$。要求给定 $U,Y$ 后，$P,Q$ 下 $X$ 的条件律相同，密度正比于
$$
     \exp\left(\sum_{\{i,l\}\subset S} J_{il} X_i\cdot X_l
                         +\sum_{i\in S} h_i(U,Y)\cdot X_i\right),
       \qquad
     \sup_i\left(|h_i|+\sum_{l\ne i}|J_{il}|\right)\le C_0 .
$$
在最近邻模型中只需将 $S$ 的所有外邻给在 $U,Y$ 中，且两个区域使用相同的局部 Gibbs 核。取 $P\ll Q$，$D(P\Vert Q)<\infty$，写
$$
 \begin{aligned}
   B&=\log(dP_{U,X}/dQ_{U,X}),\\
   m_-&=D(P_{U,X}\Vert Q_{U,X})-D(P_U\Vert Q_U),\\
   m_+&=D(P\Vert Q)-D(P_{U,X}\Vert Q_{U,X}),\qquad M=m_-+m_+ .
 \end{aligned}
$$
允许给 $X$ 加入[独立观测](gram.md#一任意独立点组的条件矩阵) $H$，两律均用同一通道。要求各点条件密度为正，关于自旋的对数一、二阶导数有统一界。取 $D\subset S$ 内部无边，置
$$
  \mathcal F=\sigma(U,X_{S\setminus D},H),\qquad
   G=\mathbb E_P[\nabla_D B\otimes\nabla_D B\mid\mathcal F] .
$$
用 $\mathcal P_1 G=G$，$\mathcal P_2 G$ 保留各点的 $N\times N$ 对角块，其余块取零。

**定理。** 对 $p=1,2$，$u\ge C$，
$$
 \boxed{\quad
 \mathbb E_P\|\mathcal P_p G\|_{\rm HS}
     \le C\left(u m_+ +u^{1-p}m_-+(1+M)e^{-c u^p}\right).
 \quad}                                                              \tag{1}
$$
从而在 $m_+>0$ 时，
$$
 \mathbb E_P\|\mathcal P_p G\|_{\rm HS}
      \le C\left(m_+\,\ell^{1/p}+m_-\,\ell^{1/p-1}\right),
     \qquad \ell=\log\frac{e(1+M)}{m_+}.                             \tag{2}
$$
在 $m_+=0$ 时左端为零。常数只依赖 $N,C_0$ 和观测导数界。$p=2$ 的结论例如给出
$$
 \frac{\mathbb E_P|\nabla_D B|^2}{\sqrt{N |D|}}
                  \le \mathbb E_P\|\mathcal P_2 G\|_{\rm HS}
                 \qquad (|D|>0).
$$
格点数的平方根只在改取迹时出现。

## 二　分部积分与大值部分

将 $Q$ 换成 $Q'=P_U Q(\cdot\mid U)$，记
$$
      r=\frac{dP}{dQ'},\qquad
      g=\mathbb E_{Q'}[r\mid U,X],\qquad
      W=r\log(r/g)-r+g .
$$
则 $r$ 只依赖 $U,Y$，$g$ 是 $U,X$ 上的密度比，$\nabla_D\log g=\nabla_D B$。在给定 $U$ 后，$X$ 的密度是有界场 Gibbs 核的混合，在固定有限 $S$ 上有一致正上下界并可对 $X$ 求导。因此 $g>0$ 且对 $X$ 光滑。加上 $H$ 后仍有
$$
       \mathbb E_{Q'}[r\mid U,X,H]=g,\qquad
          W\ge0,\qquad \mathbb E_{Q'}W=m_+ .
$$

取任意 $\mathcal F$ 可测的对称矩阵 $K=\mathcal P_p K$，$\|K\|_{\rm HS}\le1$。用[矩阵试验](gram.md#二条件密度的二阶导数)的记法，令 $k$ 是给定 $U,Y,X_{S\setminus D},H$ 后 $X_D$ 的条件密度，$V_b=\Pi_{X_i}e_a$，$b=(i,a)$，$\mathcal T_b f=\operatorname{div}(V_b f)$，并置
$$
             Z_K=\sum_{b,c} K_{bc}\frac{\mathcal T_b\mathcal T_c k}{k}.
$$
此时 $k$ 是各点的乘积。按[条件矩阵指数估计](gram.md#三矩阵试验的指数界)，在 $P,Q'$ 下均有
$$
    \Pr\{|Z_K|>t\mid U,Y,X_{S\setminus D},H\}
                         \le C e^{-c t^p},\qquad t\ge0.              \tag{3}
$$
$p=1$ 用算子范数至多一，$p=2$ 只用独立有界的同点对角块。

**恒等式。** 有
$$
              \mathbb E_P\operatorname{Tr}(KG)
                          =\mathbb E_{Q'} W Z_K.                    \tag{4}
$$
给定 $U,Y,X_{S\setminus D},H$ 后，$K,r$ 不读 $X_D$。对 $W$ 中的 $-r\log g+g$ 作两次球面分部积分，其余两项积分为零。记 $D_b=V_b\cdot\nabla$，则右边变成
$$
        \mathbb E_{Q'}\sum_{bc}K_{bc}
                       (-r D_c D_b\log g+D_c D_b g).
$$
对 $U,X,H$ 取条件均值可将 $r$ 换成 $g$，链式法则给出
$g(D_c\log g)(D_b\log g)$，证明 (4)。若 $m_+=0$，由 $W=0$ 即得结论。

为控制 (4) 的大值部分，记 $T=|Z_K|{\bf 1}_{|Z_K|>u}$。用
$$
      W\le (r\log r-r+1)+r\log_- g+g ,
              \qquad\log_- g=\max\{0,-\log g\}.
$$
第一项只读 $U,Y$，由 (3) 乘 $T$ 后在 $Q'$ 下的均值至多为 $C M e^{-c u^p}$。第二项换到 $P$，有 $P(g<e^{-t})\le e^{-t}$，故 $\mathbb E_P (\log_- g)^2\le2$，再用 (3) 和 Cauchy 得上界 $C e^{-c u^p}$。第三项换到 $\widehat Q=g Q'$，其相对于 $Q'$ 的相对熵为 $m_-$。取充分小的固定 $a>0$，由 (3) 有
$$
      \log\mathbb E_{Q'}\exp(a u^{p-1} T)\le C e^{-c' u^p},
$$
因为当 $t>u$ 时 $u^{p-1}t\le t^p$。相对熵变分给出
$$
               \mathbb E_{\widehat Q} T\le C u^{1-p}m_-+C e^{-c' u^p}.
$$
在其余部分用 $\mathbb E_{Q'} W=m_+$ 即得 (1) 的右端。取 $K=\mathcal P_p G/\|\mathcal P_p G\|_{\rm HS}$，分母为零时取零，得 (1)。选 $u$ 为 $\ell^{1/p}$ 的充分大固定倍数即得 (2)。

## 三　同心立方壳上的端面位移

在 $[-L,L]^3$ 上取普通自由边界律 $P$，沿一根坐标轴的正方向增加一张最外层得到 $Q$，投影到原立方体。若 $\mathcal V$ 位于该轴坐标 $\le\lfloor L/3\rfloor$ 的半柱中，则
$$
                  D(P_{\mathcal V}\Vert Q_{\mathcal V})
                                    \le C\log^2(2L).                \tag{5}
$$
确实，取 $j=\lfloor L/3\rfloor$，整段 $[-L,j]$ 横层上的对数比为
$B_j+\log(Z_{2L+1}/Z_{2L})$，见[一步似然](fisher.md#二延长一层的条件熵)。$T$ 的首值归一后配分比至多一，$P(B_j)\le C\log^2(2L)$，见[实层求和](fisher.md#五对实层求和)。再取投影即得 (5)。

取固定格点为共同中心，记 $C_r$ 为闭的 $\ell^\infty$ 半径 $r$ 立方体，$S_r=C_r\setminus C_{r-1}$，使 $C_{R+1}$ 在上述半柱内并距原立方体边界至少一步。写
$$
     B^{\rm s}_r=\log(dP_{C_r}/dQ_{C_r}),\qquad
     d_r=D(P_{C_r}\Vert Q_{C_r}).
$$
由共同的内部 Gibbs 核，$B^{\rm s}_r$ 只依赖 $X_{S_r}$。在 (1) 中取 $U=X_{C_{r-1}}$，$X=X_{S_r}$，$Y=X_{S_{r+1}}$，有 $m_-=d_r-d_{r-1}$、$m_+=d_{r+1}-d_r$。各壳可分别选无内部边的 $D_r\subset S_r$ 和独立观测，记相应的矩阵为 $G_r$。取 $u=C'\log^{1/p}(2L)$，由 (1)、(5) 得
$$
    \boxed{\qquad
        \sum_{r=1}^R \mathbb E_P\|\mathcal P_p G_r\|_{\rm HS}
                           \le C\log^{2+1/p}(2L).
    \qquad}                                                          \tag{6}
$$
对奇偶两色使用 $p=2$ 的结果，由 $|S_r|\le C r^2$，
$$
           \sum_{r=1}^R
            \frac{\mathbb E_P|\nabla_{S_r} B^{\rm s}_r|^2}{r}
                                \le C\log^{5/2}(2L).                \tag{7}
$$
这对任意给定的轴向位移成立。只要 $C_{R+1}\subset[-L/3,L/3]^3$，六个方向可同时相加。对一般嵌套区域，只需当次增加的点集之全部外邻都已在下一步给出，且最外区域满足 (5)，则 (6) 同样成立，(7) 中把 $r$ 换成当次点数的平方根。

## 四　逐壳向内预测局部函数

还可以沿相反方向读取，不使用位移。取三维无限格上的任意 Gibbs 律 $P$，以及依赖 $C_a$ 内自旋的实函数 $f$，$|f|\le1$。置
$$
       h_r=\mathbb E_P[f\mid X_{S_r}],\qquad
          dQ=\frac{1+f/2}{1+P(f)/2}\,dP.
$$
则
$$
 \boxed{\qquad
       \sum_{r\ge a+2}
          \frac{\mathbb E_P|\nabla_{S_r} h_r|^2}
                    {r\sqrt{\log(2r)}}\le C .
 \qquad}                                                             \tag{8}
$$
这里 $h_r$ 取内部 Gibbs 核给出的光滑版本。给定整个 $C_{r-1}$ 外的自旋时预测仍为 $h_r$。依次令 $U$ 为 $C_r$ 外全部自旋，$X=X_{S_r}$，$Y=X_{S_{r-1}}$。两律在 $S_r$ 上给定其余自旋后的条件核相同，$B$ 等于常数减 $\log(1+h_r/2)$。故
$|\nabla h_r|\le3|\nabla B|$，各壳的 $m_-$ 之和、$m_+$ 之和分别至多 $D(P\Vert Q)\le \log 3$。在 (1) 中取 $p=2$、$u=C'\sqrt{\log(2r)}$，对两种颜色分别除以 $u$ 后求和即得 (8)。同样推导适用于有限体积内所有外邻完整的壳。

(7)、(8) 给出两种相反预测的空间梯度界。它们还没有控制一个壳上两份边缘率之间的期望差。即使条件 Gibbs 核有统一谱隙，边缘化外部自旋后的壳层未必由同一个谱隙估计覆盖。
