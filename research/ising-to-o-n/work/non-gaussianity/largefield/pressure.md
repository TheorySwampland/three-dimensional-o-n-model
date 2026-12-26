# 全部分量同时耦合的次临界压强与主模临界窗口

**研究推导，待复核。** 固定有限 $N\ge3$，三维零场最近邻单位球面，在[偶周期磁化率端点](../continuation/README.md#阈值态与单位)先取偶周期热力学极限。假设 W，取[可积二荷纪录及主窗](../harmonic/strong.md#主磁窗及一条新桥)，按充分大的有限偶周期对角列工作。下文把[固定空间分块的窗口](../continuation/response/ising.md#固定空间分块的双层窗口)推广到全部格点都有竖边的图。各格点的两层在全部 $N$ 个方向同时耦合，非主模式的共同系数可以是任意固定 $0\le q<1$。在 $q=1$ 所需的界仍缺。

## 记号和结论

令 $Y_i$ 为方窗内自旋除以单分量协方差算子范数的平方根，$K$ 为所得单分量协方差，$Kv=v>0$，$\|v\|_2=1$。设 $M=\sum_i v_iY_i$，$d=1-\mathbb E(M^1)^4/3=\eta^4\to0$，$\tau=\eta^2$，在共同子列上取
$$
 \mathcal L(u)=\lim_R e^{-|u|^2/(2\tau)}\mathbb E e^{u\cdot M/\eta},
       \qquad
 \mathcal I(s)=(2\pi)^{-N/2}\int_{\mathbb R^N}
                           \mathcal L(u)^2 e^{s|u|^2}\,du ,
$$
见[单层磁根和剖面](../continuation/response/ising.md#固定空间分块的双层窗口)。$K$ 的降序特征值极限记为 $1=\ell_1>\ell_2\ge\cdots$。它们按平方可和范数收敛，置
$$
        D(q)=\prod_{j\ge2}(1-q^2\ell_j^2)^{-1/2}.
$$
原零场取独立两份，用撇号区别。写
$$
    W_I=\sum_iY_i\cdot Y'_i,\qquad U=M\cdot M',\qquad B=W_I-U .
$$
对任意固定 $q\in[0,1)$ 有
$$
 \boxed{\begin{aligned}
      \lim_R\mathbb E e^{q W_I}
                  &=(1-q^2)^{-N/2}D(q)^N,\\
      \lim_R\eta^N\mathbb E e^{(1+s\tau)U+q B}
                  &=\mathcal I(s)D(q)^N
                       \qquad (|s|\le s_0).
 \end{aligned}}                                                      \tag{1}
$$
这里 $s_0>0$ 可取绝对常数。允许 $q$ 随图变化且有严格小于一的极限，右侧用极限参数。特别是第二式保留了秩一临界压强中**全部**非主空间模式在系数 $q$ 下的行列式。第一式在零场的次临界耦合中无须任何块方向的负关联。

## 初始强场的重叠

写 $\mathbb E_h$ 为两份各自按 $e^{h\cdot M}$ 倾斜归一后的独立律，$h\in\mathbb R^N$，$|h|\eta$ 有界。在这一律下取中心读数
$$
          D_i=Y_i-v_i h,\qquad D'_i=Y'_i-v_i h,
               \qquad W_h=\sum_i D_i\cdot D'_i.
$$
令 $m=\mathbb E_h Y$，则
$$
            \|m-vh\|_2\to0,\qquad
            \|\operatorname{Cov}_h(Y)-K\otimes I_N\|_{\rm F}\to0 . \tag{2}
$$
后一式是[横向和纵向的平方收敛 (7)](../harmonic/strong.md#两次正分解)。第一式补充说明。旋转至 $h=t e_1$，按[单弱腿交错 (5)](../arrival/linear.md#一根弱腿的两场亲和度)
$$
       0\le t v_i-m_i^1\le \tfrac12 t^3 v_i\delta_i,\qquad
           \delta_i=\sum_j \pi_j S_{ij},\quad\pi_i=v_i^2 .
$$
这里 $S_{ij}=1-\mathbb E[z_i z_j\bar z_v^2]/(2 v_i v_j)$，
$z_i=(Y_i^1+\mathrm iY_i^2)/\sqrt2$。用[大矩阵元的行集合 (4)](../harmonic/strong.md#大矩阵元的行集合)，$S$ 在 $\pi$ 下为半正定核，$\|S\|_{\rm HS}=o(\eta^2)$，且 $(1,S1)_\pi=\eta^4$。故
$$
             \sum_i\pi_i\delta_i^2\le
                 \|S\|_{\rm HS}(1,S1)_\pi=o(\eta^6),
$$
即得所需。这个用法不需另给主窗盒界的退化估计。

$K$ 作分片常值核后按二次均值收敛，见[普通核的平方尾](../continuation/space/read.md)和[主窗收敛](../continuation/weight/apply.md#主窗的收敛)。这里用把格点空间等距嵌入格胞常值函数的单位。具体地，方窗两点核按 $g_R$ 除后在分离点收敛，受 $C|x-y|^{-\rho}$ 控制，$\rho<3/2$。故按其算子范数归一后仍有上述收敛，极限核严格正，给出所说谱隙。固定正特征值门槛以上的单位特征向量逐点都由 $C v_i$ 支配，由 $(K^2)_{ii}\lesssim v_i^2$ 和特征方程即得。

取任意固定份数的上述中心场，记独立份号为 $b$。在所有固定正极限特征值的有限组空间模式上，中心场读数联合收敛到 $\sqrt{\ell_j}G_{bj}$，$G_{bj}$ 是相互独立的标准 $N$ 维高斯向量，用[强磁场下的实测试 (2)](../continuation/response/ising.md#单层与实场)。同时，任意两个不同份号的任意坐标重叠满足联合收敛
$$
       \sum_i D_{b,i}D_{c,i}^{\mathsf T}
                \ \Longrightarrow\ \sum_{j\ge1}\ell_j G_{bj}G_{cj}^{\mathsf T},
                        \qquad b\ne c.                              \tag{3}
$$
确实先取有限多个空间模式。余项每一分量的二阶矩是两份相应二阶矩阵在余子空间压缩后的迹乘积，按 (2) 及平方尾可任意小。有限组矩也都收敛，因为[中心化重叠 (2)–(3)](center.md#同一图或两份独立图上的重叠)给各读数一致的小指数矩。尤其 $W_h$ 的极限是右边矩阵的迹。

## 把竖直系数从零移到任意固定次临界值

令 $\mathbb Q_{q,h}$ 是相对 $\mathbb E_h$ 乘 $e^{q W_h}$ 后归一的律。重要的是它仍为铁磁图。相对原两层零场，指数为
$$
          q W_I+(1-q)h\cdot(M+M')+q |h|^2 .
$$
扣去常数，外场同轴，所有竖边都非负。取两份独立的双层系统，四层按 $(1,2),(3,4)$ 分组。对 (3) 中的有界连续测试及各阶矩，在 $\mathbb Q_{q,h}^{\otimes2}$ 下的联合极限，是将相应高斯系统按每组
$$
                \exp\!\left(q\sum_j\ell_j G_{1j}\cdot G_{2j}\right)
$$
倾斜归一，另一组相同。相应的单组归一因子满足
$$
             \mathbb E_h e^{q W_h}
                \longrightarrow \prod_{j\ge1}(1-q^2\ell_j^2)^{-N/2}.
                                                                    \tag{4}
$$
在极限中，组内各模式仍是中心高斯，每坐标一对的协方差为
$$
       \frac{\ell_j}{1-q^2\ell_j^2}
             \begin{pmatrix}1&q\ell_j\\ q\ell_j&1\end{pmatrix}
$$
（已乘回 $\sqrt{\ell_j}$），各 $j$ 相互独立。高斯乘积及矩的计算可先取有限多个模式，由 $\sum_j\ell_j^2<\infty$ 以及可略增 $q$ 后的一致指数矩界取限。

证明从 $q=0$ 逐步移动。设 (4) 和上述四层联合极限到 $q$ 已成立。沿外场方向取第一轴，令 $A$ 为 $\mathbb Q_{q,h}$ 中两层所有点的横向二点矩阵，$A_{12}$ 为两层之间的子块。用 $B_{bc}^{(j)}=\sum_iD_{b,i}^jD_{c,i}^j$ 记某坐标的重叠。则
$$
 \begin{aligned}
     \operatorname{tr} A_{12}
             &=\mathbb E_{\mathbb Q_{q,h}} B_{12}^{(2)},\\
     \|A\|_{\rm F}^2
             &=\mathbb E_{\mathbb Q_{q,h}^{\otimes2}}
                         (B_{13}^{(2)}+B_{24}^{(2)})^2,\\
     \sum_{i}\big|\mathbb E_{\mathbb Q_{q,h}}D_{1,i}\big|^2
             &=\mathbb E_{\mathbb Q_{q,h}^{\otimes2}} B_{13}^{(1)}\to0 .
 \end{aligned}                                                       \tag{5}
$$
前两式上极限分别至多 $C/(1-q)$ 与 $C/(1-q)^2$，由极限协方差直接求和。第二式使用了独立的两组，末式还用均值只能沿第一轴。$h=0$ 时任选第一轴。

因此[中心化重叠 (2)–(3)](center.md#同一图或两份独立图上的重叠)现在可在带竖边的图上使用。两张表分别是同一图的第一层与第二层，表间的对角和正好为 (5) 第一行。对任一固定 $q_*<1$，当 $q\le q_*$，有 $\delta>0$ 只依赖 $q_*,N,\sum\ell_j^2$，使
$$
                \limsup_R
                   \mathbb E_{\mathbb Q_{q,h}} e^{2\delta|W_h|}
                         \le2 .
$$
可令 $\delta=c(1-q_*)$。故对任意 $0\le a\le\delta$，$q+a\le q_*$，可在每组乘 $e^{a W_h}$ 并通过联合极限，包括任意固定矩。后者用原联合极限的更高矩和 Cauchy，或同一指数矩缩小 $\delta$。这给出 $q+a$ 处的全部断言。每个 $[0,q_*]$ 只需有限次。最后一步的 $a$ 也可随图趋于固定值，因而 (4) 可用于变化的 $q$。独立组还可全部保持更多份。取 $h=0$ 就得 (1) 的第一行。

## 只在线性化主模时通过临界值

给定 $x\in\mathbb R^N$，记
$$
       J_R(q,x)=\mathbb E
               \exp\{q W_I+(1-q)x\cdot(M+M')-(1-q)|x|^2\}.
$$
由 (4) 和单层剖面，对每个固定 $u$ 以及 $q$ 严格次临界，
$$
   J_R(q,u/\eta)=
     \big[e^{-|u|^2/(2\tau)}\mathbb E e^{u\cdot M/\eta}\big]^2
       \mathbb E_{u/\eta} e^{q W_{u/\eta}}
       \ \longrightarrow\
       \mathcal L(u)^2 (1-q^2)^{-N/2}D(q)^N.                       \tag{6}
$$
而且在任一 $q\in[0,q_*]$ 上可取 $c>0$ 绝对、$C_{q_*}<\infty$，使
$$
                       J_R(q,u/\eta)\le C_{q_*} e^{-c|u|^2}.
$$
在 $|u|\le1$ 上由上述允许参数变化的收敛即得。对 $r=|u|^2$，$\log J_R(q,u/\eta)$ 为凹函数，因为在有竖直耦合 $q$ 的实际零场图上，施加的是非负共同磁窗，磁配分有实负根乘积，再减去关于 $r$ 的线性项。由单层乘积，$\log\mathcal L(e_1)^2\le-c_0<0$，例如对 $0\le y\le1/2$ 有 $\log(1+y)-y\le-y^2/3$ 且各归一根的平方和为一。由 (6) 取 $r=0,1$ 的弦，控制 $r\ge1$ 即得支配。

置 $a=1-q+s\tau>0$，$|s|$ 充分小，$b'=(1-q)^2/a$。由
$U=|M+M'|^2/4-|M-M'|^2/4$，把第一项线性化并换元，得
$$
 \begin{aligned}
   \eta^N\mathbb E e^{q W_I+aU}
      &=\left(\frac{b'}{\pi}\right)^{N/2}
          \int_{\mathbb R^N}
               e^{s(1-q)|u|^2/a} J_R(q,u/\eta)\\
      &\hspace{34mm}\cdot
         \mathbb E_{\mathbb Q_{q,u/\eta}}
                               e^{-a|M-M'|^2/4}\,du .
 \end{aligned}
$$
其中 $b'\to1-q$，$M-M'$ 在该律下趋于协方差 $2I_N/(1+q)$ 的中心高斯，由第一模式的联合收敛。故末期望趋于 $[(1+q)/2]^{N/2}$。在 $|s|\le s_0$ 取 $s_0<c/4$ 可用上述支配。合并常数即得 (1) 的第二行。

同一计算可带入 $(\eta M,\eta M',\tau W_I)$ 的有界连续测试，极限积分中读数替换为 $(u,u,|u|^2)$。确实在每个固定 $u$ 上，两份中心主模及中心重叠均紧，差模式权至多一。实际 $\tau\sum_iY_i{Y'_i}^{\mathsf T}$ 也可同时保留，极限为 $u u^{\mathsf T}$。以上给出趋于临界而仍容许任意固定的 $1-q>0$ 的压强。逼近 $q=1$ 时，本页的增量半径随 $1-q$ 缩小，尚未排除非主空间次数向无穷逃逸。
