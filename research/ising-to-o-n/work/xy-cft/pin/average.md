# 在强白表上按位置平均的真盒信息

**条件原格定理，研究推导待复核。** 三维 $\beta_\chi$ 零场自由 XY，假设 W、H。写
$$
       q=2\Delta,\qquad \kappa_*=2D_2-q,\qquad
             1<q<D_2<\kappa_*<3-q .
$$
使用[严格端点](../endpoint/coincidence.md)。以 $R$ 为宏观格长，$g$ 为要补读的真盒半径，$r$ 为现有白表的自然半径。取固定 $0<\theta<1$ 及
$$
   N=R/g\ge(\log(2+R))^{A_0},\qquad
                r\asymp R N^{-\theta},\qquad N\to\infty .
$$
$A_0$ 取充分大。令 $T$ 读 $Q_R$ 及 $Q_{4R}$ 外的全部真角或其私有报告。已有报告 $Y_t$ 是 $Q_{3R}\setminus Q_{2R}$ 中每点独立的
$$
                    \sqrt{t/X_r}\,s_x+N_x,\qquad 1\le t\le2 ,
$$
$X_r$ 是普通二点盒和。可另有固定资料 $V$，支撑在 $Q_{7R/2}\setminus Q_{3R/2}$ 的真角上，与下面所有中心相距至少 $5r$，以 $Y_t$ 一并表示。它的读取及私有随机数不依赖 $t$，与 $T$ 和白表噪声没有共用的私有随机数。中心 $o$ 在壳的中间三分之一，预取与场及噪声无关的概率表，满足
$$
                  \sup_x \Pr(|o-x|_\infty\le l)
                          \le C(l/R)^3\qquad(g\le l\le R).
$$
包括全部位置均匀及步长 $g$ 的格网均匀。写 $Z_s(o)=s_{o+Q_s}$，各项信息先固定中心。对任意固定 $\epsilon>0$，
$$
 \boxed{\quad
      \int_1^2 E_o I(T:Z_g(o)\mid Y_t)\,dt
          \le C_\epsilon N^\epsilon
                \left[(g/r)^{\kappa_*}
                                +(g/r)^q(r/R)^3\right].
 \quad}                                                            \tag{1}
$$
这里对强度和位置共同平均。第一项将[局部自然半径](single.md)上所得的 $q$ 提到 $\kappa_*>q$。第二项只付一次全壳的磁响应，已经在宏观半径上有严格小量。

## 原格参数的一例

用全局参数 $d>D_2$ 充分接近 $D_2$，取
$$
              g\asymp R^{1-d/3},\qquad
                     r=R^{(3-d)/(3-q)+o(1)} .
$$
允许选择 $X_r\asymp g^3$。若 $r$ 有上式的 $o(1)$ 变化，以下证明各幂也只变化 $o(1)$。有某个 $\xi>0$ 使
$$
      \boxed{\qquad
      \int_1^2 E_o I(T:Z_g(o)\mid Y_t)\,dt
                       \le C (g/R)^q R^{-\xi}.
             \qquad}                                               \tag{2}
$$
确实
$$
 \kappa_*(3-D_2)-D_2(3-q)=(D_2-q)(3-2D_2)>0.
$$
故 $(g/r)^{\kappa_*}$ 的衰减幂为 $\kappa_* q(3-d)/(3(3-q))>qd/3$。第二项为 $(g/R)^q(r/R)^{3-q}$，$d>q$ 留出严格余量。尤其可以对 $R^d$ 个位置每个用一次 (2)，乘上[真盒的稀有外壁系数](../transmission/magnetic.md) $g^{-\kappa_*+\eta}$ 后总量趋零。事实上在 $d=D_2$ 时，
$$
      d-(1-d/3)\kappa_*-qd/3
                      =-\tfrac13(D_2-q)(3-2D_2)<0 .
$$
这个用法要求每次都满足 (1) 的历史和位置平均条件，没有把先前已给的其它密集真盒当作任意白表。若 $G=G(T)$ 模至多一，(1)–(2) 左端均可换为相应的
$E|E[G\mid Z_g(o),Y_t]-E[G\mid Y_t]|^2$，由 Pinsker 只差常数。若 $G$ 为归一磁窗，按次高斯尾在 $\sqrt{C\log N}$ 处截断即可，余量可吸收对数。

## 局部撤下白表

以下在固定的中心及 $t$ 上计算。在一步内 $g\le s<S\le r$，$S/s$ 是 $N$ 的固定正幂。以 $D$ 表 $Y_t$ 中在 $o+Q_S$ 外的全部已有资料，$W_0$ 为 $o+Q_{2s}$ 内的报告，$W$ 为两者之间的报告。由链式公式
$$
 \begin{aligned}
     I(T:Z_s\mid Y_t)
       &\le I(T:Z_s,W_0,W\mid D)\\
       &\le I(T:Z_{2s}\mid D)+I(W:Z_s,T,W_0,D).
 \end{aligned}                                                       \tag{3}
$$
第一项由私有处理得到，第二项即把已有条件也移到 $W$ 的对侧。这个次序的好处是 $W$ 与 $Z_s$ 有正比例间隙。我们有
$$
   I(W:Z_s,T,W_0,D)+I(T:W_0,W\mid D)
                                  \le C X_S/X_r.                    \tag{4}
$$

说明局部估计。在半径为 $l$ 的任一小盒内有一组白表信号，已知资料包括其四倍盒以外任意真资料以及四倍盒内其它位置的白报告。$l\le r$ 且所有局部报告强度至多 $2/X_r$。若没有其它非白资料进入四倍盒，所选位置的条件白表对纯噪声的平均相对熵至多 $C X_l/X_r$。这由[局部后验 (5)](single.md#内部一片的后验二阶矩)及[精度导数](../isolation/volume.md#单位体积的信息)直接得到。具体地，对四倍盒外补给真角，将本组报告的强度从零线性增加，条件熵导数至多
$$
         C(X_l/X_r)\, E\Vert E[H H^{\mathsf T}\mid\text{已有资料}]
                                 \Vert_{\rm HS},\qquad
                      H=(s_x/\sqrt{X_l})_{x\in\text{本组}},
$$
因条件均值的模平方不超过条件二阶矩阵的算子范数。该期望一致有界。也可直接用[空环证明 (5)](rim.md#只在外围选择一道空环)的无真盒版本及精度凸性。

将 $W$ 按距 $o$ 的二进半径 $l$ 分组，每组再分为有界个直径至多 $l/32$ 的位置集。对 (4) 第一项依次作链式估计，每份条件费用至多上述局部熵，因其四倍盒均离开 $Z_s$。由正规变化 $\sum_l X_l\le C X_S$。对第二项把整个 $Q_S$ 视为一组即可。这里 $T,V$ 均离开所需四倍盒，中心距壳缘有宏观余量。该证明还允许 $W_0,W$ 有共同的格贴边，没有用到条件信息沿加表单调。

## 在同一份历史下迭代

取 $\kappa\in(q,\kappa_*)$，任意接近 $\kappa_*$。按固定大整数 $J$ 分档
$$
           h=(1-\theta)/J,\qquad s_j\asymp g N^{jh},
                  \qquad s_0=g,\quad s_J\le r,\quad s_J\asymp r .
$$
每步取 $s=s_j, S=s_{j+1}$，$\rho=N^{-\kappa h}$。把[整壁替换 (4)](../fractal/block.md#一次替换)用于 $Z_{2s}$ 和半径 $S$ 的外壁，不留内部旧报告，已有资料为 $D$。令 $l\asymp s N^{\eta h}$、$\omega=N^{-\Delta\eta h/2}$，$\eta>0$ 充分小，使 $\kappa<\kappa_*(1-\eta)$。试读 $B_j$ 是该文的一枚截断线性磁窗，系数为 $\omega/a_l$ 乘一座边长约 $l/8$ 的均匀概率 $f_{oj}$。由[对数长度比版本](../fractal/series.md#小盒接触及两阶接线)，只要 $A_0$ 充分大就有
$$
  I(T:Z_{2s}\mid D)
       \le (1-\rho) I(T:B_j\mid D)
                      +\rho I(T:Z_S\mid D)+ C_K N^{-K}
$$
对预定任意 $K$。外壁换成 $Z_S$ 只会增加该项。用 (3)–(4) 把 $W_0,W$ 放回右端条件，得到
$$
  I(T:Z_{s_j}\mid Y_t)
   \le I(T:B_j\mid Y_t)+
       \rho I(T:Z_{s_{j+1}}\mid Y_t)+ C X_{s_{j+1}}/X_r+C_K N^{-K}.
                                                                    \tag{5}
$$
确实给任一右端的第二变量加上 $(W_0,W)$ 至多多付 $I(T:W_0,W\mid D)$ 即可把它们改记成条件。这里每层保留的都是原来那张 $Y_t$，没有将上一层 $B_j$ 加到下一层。终值由 $I(T:s_{Q_{7R/2}\setminus Q_{3R/2}})\le C$ 控制，把本层资料一并放到第二端即可。

## 主项的共同响应

令
$$
       e_x(t)=E|E[s_x\mid T,Y_t]-E[s_x\mid Y_t]|^2 .
$$
按[全终端的平方信息 (1)](../tilt/information.md#整个终端的平方信息)，
$$
                    \int_1^2\sum_x e_x(t)\,dt\le C X_r ,
$$
其中求和在整张白表。按[截断线性读数 (5)](../fractal/fisher.md#任意历史后的线性读数)，
$$
       I(T:B_j\mid Y_t)
         \le C\omega^2 a_l^{-2}\sum_x f_{oj}(x)e_x(t)+C_K N^{-K}.
$$
此处全部中心和全部档次使用**同一张响应表**，中心概率假设给 $E_o f_{oj}(x)\le C/R^3$。于是
$$
   \int_1^2 E_o I(T:B_j\mid Y_t)\,dt
        \le C (s_j/r)^q (r/R)^3 N^{O(\eta h)+o(1)}+C_K N^{-K}.
$$
最后一步是 $a_l^{-2}X_r/R^3\asymp(a_r/a_l)^2(r/R)^3$ 和正规变化。

以 $\rho^j$ 乘各步费用求和。每项主费用至多为 $(g/r)^q(r/R)^3 N^{O(\eta h)+o(1)}$，因 $\kappa>q$。撤表费用
$$
        \rho^j X_{s_{j+1}}/X_r
           \le C (g/r)^\kappa
                           N^{(3-q)h+o(1)}
$$
因 $3-q>\kappa$。终值至多 $C(g/r)^\kappa$。先选 $\kappa$ 足够接近 $\kappa_*$，再按 $\epsilon$ 选 $J$ 充分大、$K$ 充分大，最后增大 $A_0$，即得 (1)。
