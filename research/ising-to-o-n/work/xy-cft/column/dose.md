# 真正剂量倍率上的单步展开

**原格推导，待复核。** 接[全部阶乘密度](table.md)，取 $s\ge2$ 或用该文的解析矩形版本。沿用 $b\ge2$ 整数、$c=3\log b$、$R=b^i$、$i\ge0$、$d_i$ 和多项式包络 $a_i$。本页把匹配总强度的结论转回以实际单位场强为基准的源表，在 $-\infty<v\le0$ 整个半轴上保留一阶变分和二阶余量。$v$ 是**对数场强比**，$u$ 仍为**对数端点总强度**。

## 两个坐标

写 $X_i^*(u)=X_{b^i}(u)$，设
$$
   \tau_i(u)=\log\frac{h_R(u)}{h_R(0)}
        =\int_0^u X_i^*(s)\,ds,\qquad
   u_i(v)=\tau_i^{-1}(v),\qquad
   \ell_i=\tau_i(-c)=\log \lambda_R .
$$
由 $1/2\le X_i^*\le1$，$2v\le u_i(v)\le v$ 于 $v\le0$。$\lambda_R=h_{bR}(0)/h_R(0)$ 是[真实增益](../relative/source.md#真实倍率是根导数的解析函数)。在同一 $v$ 上比较时，真实外场是 $e^v h_R(0)$ 和 $e^v h_{bR}(0)$。

对支在固定立方体 $D$ 的有界可测两号扰动 $\zeta$，$1+\zeta$ 取值在给定右半平面紧集，记
$$
     B_i(u;\zeta)= e^{-u} V_i(u;\zeta),\qquad
           W_i(v;\zeta)=B_i(u_i(v);\zeta),
$$
$V_i$ 是[对数配分增量](table.md#共同的一阶项)。$\Delta$ 表指标 $i+1$ 的量减去 $i$ 的量，括号内的自变量保持不变。设
$$
     B_*(\zeta)=\tfrac12\sum_{\sigma}\int_D\zeta_\sigma,\qquad
        I_i(u)=\int_0^u \Delta X_i^*(w)\,dw .
$$
有 $\epsilon>0$，以下常数可依赖 $D$、源紧集和固定的导数阶数。则
$$
  \boxed{\begin{aligned}
      |W_i(v;\zeta)-B_*(\zeta)|&\le C e^{\epsilon v},\\
      |\Delta W_i(v;\zeta)|&\le C a_i (1+|v|)^{M+1} e^{\epsilon v},\\
      \Delta W_i(v;\zeta)
         &=\Delta B_i(u;\zeta)
             -\frac{\partial_u B_i(u;\zeta)}{X_i^*(u)} I_i(u)
             +O\big(a_i^2 (1+|v|)^{2M+2}e^{\epsilon v}\big),
                      \qquad u=u_i(v).
   \end{aligned}}                                                     \tag{1}
$$
任何给定有限个有界源方向上的复导数保持结论，另乘各方向上确界范数之积。若换成[实际局部计数律](table.md#任意局部表的低剂量割线)，将 $B_i$ 改为 $e^{-u}(\mathfrak p_i(u)-\delta_\varnothing)$，则 (1) 在任意固定指数权的全变差范数中仍成立，$B_*$ 换成单枚强度 $dz/2$ 的添加算子作用于空配置，即
$$
           \tfrac12\int_{D\times\{\pm\}}(\delta_{\{z\}}-\delta_\varnothing)\,dz .
$$

由[匹配强度的实际步长 (3)、(5)](table.md#单一实际步长)，有
$$
    |\Delta X_i^*(u)|\le C (1+|u|)^M a_i,\qquad
       |I_i(u)|\le C(1+|u|)^{M+1} a_i.
$$
令 $u'=u_{i+1}(v)$。用 $\tau_{i+1}(u')=\tau_i(u)$，先得 $|u'-u|\le 2|I_i(u)|$。再对 $\tau_i$ 作一次 Taylor，对 $I_i$ 用区间内导数上界，得
$$
          u'-u=-I_i(u)/X_i^*(u)
                      +O\big((1+|v|)^{2M+2} a_i^2\big).
$$
单表的 $B_i-B_*$ 及其任意固定阶 $u$ 导数均有 $C e^{\epsilon u}$ 上盖，由[共同一阶项 (7)](table.md#共同的一阶项)的单表证明给出。$\Delta B_i$ 及一阶导数上界为 $C(1+|u|)^M e^{\epsilon u}a_i$。计数律版用同文 (6) 的容斥，单表扣去第零和第一阶，余下同样从第二阶起。因 $u,u'\le v$，将
$B_{i+1}(u')-B_i(u)$ 写成 $\Delta B_i(u')+B_i(u')-B_i(u)$ 后作 Taylor 即给 (1)。保留这些指数因子的原因是换剂量时被微分的 $B_*$ 已不含 $u$。

## 相邻格距的真正变分

记 $\zeta_b(x,\sigma)=\zeta(x/b,\sigma)$。有
$$
 \begin{aligned}
      W_{i+1}(v;\zeta)&=b^{-3} W_i(v+\ell_i;\zeta_b),\\
      \Delta\ell_i&= I_i(-c),\\
    \boxed{\quad
      \Delta W_{i+1}(v;\zeta)
         =b^{-3}\left(
              \Delta W_i(v+\ell_i;\zeta_b)
              +\partial_v W_i(v+\ell_i;\zeta_b)\,\Delta\ell_i\right)
              +O_D\big(a_i^2(1+|v|)^{M+1}e^{\epsilon v}\big).
          \quad}                                                    \tag{2}
 \end{aligned}
$$
第一行直接由位置乘 $1/b$、总强度乘 $b^3$ 且对应的实际场强相同。由 $|I_i(-c)|\le C a_i$ 及[剂量比的紧区间](mellin.md#自主平移)，两份 $\ell$ 所在段不触及 $v>0$。对 (1) 中的精确换元用 $\partial_v u_i=1/X_i^*(u_i)$，得
$$
       |\partial_v\Delta W_i(v;\zeta)|
                       \le C a_i (1+|v|)^{M+1} e^{\epsilon v}.
$$
另有 $|\partial_v^2 W_i|\le C e^{\epsilon v}$。在第一行相减后，分别用这两个上界即得 (2)。第二项只含标尺的一行。

## 全部低剂量上的相对紧性

固定 $0<\epsilon'<\epsilon$ 和支撑 $D$。取任意在 $L^\infty(D)$ 中相对紧的允许源集合，仍用同一右半平面紧集。例如可用任意固定的 Hölder 范数球和固定的有限网格。在该集合的闭包与 $v\le0$ 上，用
$$
                \|F\|=\sup_{v,\zeta} e^{-\epsilon' v}|F(v;\zeta)|
$$
计费。则 $\Delta W_i/a_i$ 在此范数下相对紧。确实 (1) 的第二行先去掉 $v\to-\infty$ 的尾，其上界为
$C (1+|v|)^{M+1}e^{(\epsilon-\epsilon')v}$。内段按 $\partial_v$ 和乘数 Cauchy 界有一致等度连续性，故可用紧性。若只给集合内部任意可测的源，也保留全部上界和 (2) 的余量，此时不主张相对紧性。

例如 $b^i$ 趋于倍率 $b$ 固定的磁聚点 $P$，$a_i>0$。固定偏移的真实标尺趋于 $\ell_P$，$a_i\to0$，因 (3) 的指标尾可统一截断，而有限个偏移的读数都趋于同一坐标。沿同时取出的子列，写 $F_j$ 为 $\Delta W_{i+j}/a_i$ 的局部强切向，$r_j=\lim\Delta\ell_{i+j}/a_i$。可对全部整数 $j$、整数边长盒、有限网格和固定 Hölder 范数球作共同对角选择，因为 $a_{i+j}/a_i\le(1+|j|)^M$。由 (2) 得
$$
            F_{j+1}(v;\zeta)=b^{-3}\left[
               F_j(v+\ell_P;\zeta_b)
                +\partial_v W_P(v+\ell_P;\zeta_b)\, r_j\right].     \tag{3}
$$
这是[原剂量段双向更新](../relative/inside.md#在所有固定网格上同时取切向)在所选步长下的一个补充。它在整条低剂量轴上成立。没有把输出支撑放大到无穷后仍视作同一有界算子，且原坐标的非零性仍有[正交余量](packet.md#紧的双向实际比较)的限制。特别是 $v$ 换得很小时，若同时让 $D$ 随相关长度增长，不能只据本页的固定盒估计推出收缩。
