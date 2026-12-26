# 两个强端在同一分离环上同时只有极小磁化

**原格条件推导，待复核。** 三维最近邻自由 XY 于 $\beta_\chi$，取[非零全格距磁极限 W](../normalization.md)、[标准柱曲率界 H](../../os/vector/twist.md)，记号同[一端的余图障碍](residual.md)。下文大写 $H_*=h+j$ 只表实际总场。

## 结论

指定
$$
     A>3,\qquad 3-2\gamma<d<2,\qquad
               0<\sigma<d-(3-2\gamma).
$$
若[固定剂量正场检验 U](../winding/replace.md)失效，取适当小的固定 $\eta>0$，任意充分大整数 $N$ 后可取任意大的 $s$，其中有限原图、$z,l=\lfloor\eta s\rfloor,J,D,h$ 如[一端结论](residual.md#结论)。取 $j=\lambda\mathbf1_J$ 为另一有限正场，量级可在第一轮删路后取得任意大。令
$$
  E=Q_{7l}(z)\setminus Q_{2l}(z),\qquad
  F_E=\operatorname{unif}(E).
$$
分两轮读合计不超过 $N^\sigma$ 枚同号磁腿，第一轮接 $h$，第二轮接 $H_*$。存在这样得到的平方振幅表 $p'$ 同时满足
$$
 \boxed{\begin{aligned}
       K_{H_*}^{p'}(h,j)&\ge c,\\
       m_{H_*}^{p'}(F_E)&\le C a_s N^{-A},\\
       N_{\lfloor s/M\rfloor}\big(\{i\in E:p'_i<1\}\big)
              &\le C M^d \qquad(N\le M\le s).
 \end{aligned}}                                                     \tag{1}
$$
每轮在前轮取定后选取参数，按相应同号矩归一的路测度，所需各项同时成立的概率有固定正下界。$c,C$ 可依赖指定的指数与几何，不依赖 $N,s$。磁化是两个端场**同时打开**的值。由 Ginibre，第二式自动适用于所有逐点不超过 $H_*$ 的非负场，包括单独的 $h$ 或 $j$。

反向若 U 成立，任一确定删弱表满足 (1) 后两式、且在 $E$ 的未损处保留原格键，就有
$$
 K_{H_*}^{p'}(h,j)
   \le C_\eta\big[N^{3-\Delta+\epsilon-A}+N^{-1}+N^{d-2\gamma-1}\big].
                                                                    \tag{2}
$$
确实在 $Q_{6l}(z)\setminus Q_{3l}(z)$ 加 $H_{\lfloor s/N\rfloor}$ 的场，只用该环中央三分之一的层。[固定剂量的排除](residual.md#固定剂量下排除这些余图)逐层论证原样适用，(8) 的第二项只需付 $m_{H_*}^{p'}(F_E)/a_s$ 乘剂量因子，最后不送硬端极限。

## 两次抽路

先以 $A_0>A+\sigma+1$ 与 $\sigma_0=\sigma/2$ 用[一端障碍 (1)](residual.md#结论)并保留多档覆盖，得到第一轮的 $p$。给定这样的表，取充分大的有限 $\lambda$ 使
$$
        K_{H_*}^p(h,j)\ge c_0,\qquad m_h^p(U_D)\le C a_s N^{-A_0}.
                                                                    \tag{3}
$$
$c_0>0$。第一式来自该处 $T_p(J,h)$ 的定义。

用固定数目 $m$ 的小格盒盖住 $E$，均包含在 $D\setminus Q_{\lfloor3l/2\rfloor}(z)$，半径为 $l$ 的小固定比例。写 $U_i$ 为各盒均匀概率，$1\le i\le m$。置
$$
       F_{\mathbf k}= C_{H_*}^p\!\left(\sum_i k_i U_i\right),
                  \qquad f_{\mathbf k}=F_{\mathbf k}/a_s^{|\mathbf k|},
                  \qquad |\mathbf k|=\sum_i k_i .
$$
各次取位独立。任给整数 $B$，盒取得足够小后，有
$$
     F_{n\mathbf e_i}\le C^{n+1}a_s^n(n!)^{1/2-B},\qquad
     F_{\mathbf k}\le \prod_i F_{k_i\mathbf e_i}.
                                                                    \tag{4}
$$
第一式只须在盒外放 $B$ 段固定比例互离原格环，其内不带 $H_*$，用[共同转角与阶乘上界](residual.md#选取可能增长的阶数)。原格允许删弱，绝对矩在共同场点的增广图上仍由全格二点加 $C_\eta g_s$ 上盖其 Wick 配对。第二式先抽一个盒的全部路，余表上的其余同号矩由 Ginibre 只减，逐盒迭代。所有常数一致于 $p,h,j$。

令 $n=\lfloor N^\sigma/(2m)\rfloor$，取 $B$ 使 $\sigma(B-1/2)>A$。在 $0\le k_i\le n$ 上最大化 $N^{A|\mathbf k|} f_{\mathbf k}$。若某个 $k_i=n$，先抽该盒的腿，其余盒一起看，有
$$
       F_{\mathbf k}
        \le F_{n\mathbf e_i} F_{\mathbf k-n\mathbf e_i},
                 \qquad N^{An}f_{n\mathbf e_i}<1 .
$$
故最大值至少为一且在每个上边界以前取得。于是对各 $i$，
$$
 F_{\mathbf k+\mathbf e_i}\le a_s N^{-A} F_{\mathbf k},\qquad
 F_{\mathbf k-\mathbf e_i}\le a_s^{-1}N^A F_{\mathbf k}
                         \quad(k_i>0).
                                                                    \tag{5}
$$

用 $\nu$ 表第二轮的实际配对未归一测度，质量 $F_{\mathbf k}$。设 $\widehat F_{\mathbf k}$ 是先抽一条横向路后余表中的同一读数。由[同号矩的实际配偶 (8)](../marked/aperture.md#取阶及其实际配对)，保留直接配偶的真实横核，得
$$
 \begin{aligned}
 0\le\int (F_{\mathbf k}-\widehat F_{\mathbf k})\,d\mu^p_{hj,H_*}
  &\le\int (F_{\mathbf k}-\widehat F_{\mathbf k})\,d\mu^p_{hH_*,H_*}\\
  &\le 2\sum_{i:k_i>0} k_i K_{H_*}^p(h,U_i) F_{\mathbf k-\mathbf e_i}\\
  &\le C N^{\sigma+A-A_0} F_{\mathbf k}.
 \end{aligned}                                                       \tag{6}
$$
首步只是扩大正测度，亏损逐路非负。第二步使用起点权 $h$ 的线性求和，仍在同一背景 $H_*$ 中。具体地，根到场的实际配偶对应 $C_{H_*}^p(x+\sum k_iU_i)$。在反号矩中根另可直接配到任一 $U_i$，该项先付 $2K_{H_*}^p(x,U_i)$，余下同号腿拿未删表上盖。Ginibre 与两项相加给所列界。最后才用
$$
       K_{H_*}^p(h,U_i)\le K_h^p(h,U_i)= m_h^p(U_i)
                       \le C m_h^p(U_D)
$$
及 (3)、(5)。此处无需控制发散的同端读数 $K_{H_*}^p(h,h)$。

按绝对时间调换路的先后次序，再用 Ward 得
$$
 \begin{aligned}
 E_{\nu/F_{\mathbf k}} K_{H_*}^{p'}(h,j)
      &=F_{\mathbf k}^{-1}\int\widehat F_{\mathbf k}\,d\mu^p_{hj,H_*}
                       \ge c_0-CN^{\sigma+A-A_0},\\
 E_{\nu/F_{\mathbf k}} m_{H_*}^{p'}(U_i)
      &=F_{\mathbf k+\mathbf e_i}/F_{\mathbf k}
                       \le a_s N^{-A}.
 \end{aligned}                                                       \tag{7}
$$
第一行左侧的被积量至多为初始两组场的相对角曲率，由[两组场的 Rayleigh 比较](../../lee/phase/rayleigh.md#标签相位与重定向)及 H 一致有界。第二行按 $F_E\le C\sum_i U_i$ 求和。因此 (1) 前两条同时成立的概率有固定正下界。不能反过来从 $m_h^p(U_D)$ 小直接推出 $m_{H_*}^p(F_E)$ 小，第二轮的作用就在于维持第一行时压低这一增场后的量。

第二轮的起点和计数区 $E$ 到 $H_*$ 都有固定比例间隙。给出任一指定腿，余下的质量至多为 $F_{\mathbf k-\mathbf e_i}$。由[一端的覆盖估计 (7)](residual.md#辅助路的覆盖数)，按 (5) 从头应用，第二轮新增的受损点在半径 $\lfloor s/M\rfloor$ 下覆盖数超过 $C M^d$ 的概率至多为
$$
             C_b |\mathbf k|^{b+1} N^A M^{-b(d-3+2\gamma)}
$$
对任一固定正整数 $b$ 成立。若无新腿则概率为零。该估计在预删表 $p$ 上有效，因为[单路计数 (8)](../aperture/factorial.md#多尺度目标)只用原格上盖，增广边仍在远处。选 $b$ 充分大按二进档求和，概率为 $o(1)$。并入首轮覆盖数，得到 (1) 末条。两轮共用腿数至多 $N^{\sigma/2}+N^\sigma/2\le N^\sigma$。

## 整体角度与普通剂量

在 (1) 的同一张表上，取 $0\le w\le t F_E/a_s$。将 $h,j,w$ 各自转动任一角度 $\alpha,\beta,\omega$，记相应配分为 $Z(\alpha,\beta,\omega)$，未加 $w$ 的记为 $Z_0(\alpha,\beta)$。则
$$
 \begin{aligned}
     0\le K_{H_*}^{p'}(h,j)-K_{H_*+w}^{p'}(h,j)
          &\le C t N^{-A},\\
 \left|\frac{Z(\alpha,\beta,\omega)}{Z(0,0,0)}
                  -\frac{Z_0(\alpha,\beta)}{Z_0(0,0)}\right|
          &\le C t N^{-A}.
 \end{aligned}                                                       \tag{8}
$$
第二式也成立于三角 Fourier 系数之差的 $\ell^1$ 范数，未加场的函数在第三角视作常数。

第一式由[三组场比较 (4)](../../lee/phase/rayleigh.md#标签相位与重定向)即得。写 $D(w)$ 为零背景加 $w$ 的配分比。差
$$
        Z(\alpha,\beta,\omega)-Z_0(\alpha,\beta) D(w)
$$
的全部 Fourier 系数非负。确实第三角次数非零时只有前项，在逐点复荷展开中系数非负。该次数为零时，$w$ 贡献的是总荷为零的组合，正负荷表成对等重。在 $h,j$ 的每一固定荷表 $P$ 下，这些项按 $Q,-Q$ 配成一对，零场 Ginibre 给 $C(P+Q)+C(P-Q)\ge 2C(P)C(Q)$，即相减后的系数非负。于是归一后的 $\ell^1$ 差至多
$$
  2\left[1-\frac{Z_0(0,0)D(w)}{Z(0,0,0)}\right]
          \le C K_{H_*+w}^{p'}(H_*,w)
          \le C m_{H_*}^{p'}(w).
$$
第一不等式使用[混合压强上界 (1)](../../lee/phase/angle.md#定理)，第二步撤去 $w$ 的背景再用 Ward。由 (1) 得 (8)。在 $w$ 上另分若干角后，上面的逐系数配对不再自动适用，这里只用一枚共同角。
