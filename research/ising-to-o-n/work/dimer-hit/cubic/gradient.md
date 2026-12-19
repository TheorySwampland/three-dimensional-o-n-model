# 自由树上四阶亏损的一条腿作逆协方差变换

本节在所有 $N\ge1$ 的有限自由树上证明一条正性。其问题来自能量方法中出现的逆二点核。这里一条腿的变换保留逐项符号，两条腿的同时变换则已经在二点 Ising 链上失败。

## 命题

在树上取单位球自旋、均匀先验、铁磁边权 $\exp(\beta_e s_x\cdot s_y)$，$0\le\beta_e<\infty$，无外场。置

$$
 X_i=\sqrt N s_i^1,\qquad G_{ij}=\mathbb E[X_iX_j]=\mathbb E[s_i\cdot s_j],\qquad
 K_{iabc}=-\kappa_4(X_i,X_a,X_b,X_c).
$$

对所有顶点与任意重合标签，

$$
 \boxed{\displaystyle T_{vabc}=\sum_i (G^{-1})_{vi}K_{iabc}\ge0.}
\tag{1}
$$

故对任意实权 $h$，若 $Gh\ge0$，则 $K(h,f_2,f_3,f_4)\ge0$ 对三个非负权成立。若 $f_j,g_j\ge0$ 且 $Gf_j\ge Gg_j$ 对每个 $j=1,\ldots,4$ 成立，则

$$
 K(f_1,f_2,f_3,f_4)\ge K(g_1,g_2,g_3,g_4).
$$

两者均由 $K_{iabc}=\sum_v G_{iv}T_{vabc}$ 和逐条替换外腿得到。若某边权为零，沿其断开树，四阶量在标签分属不同连通分支时为零，故以下只考虑严格正耦合。

## 单边估计

取定根后，给定父自旋 $s$ 的子自旋 $s'$ 满足

$$
 \mathbb E[s'\mid s]=t s,\qquad
 \mathbb E[s's'^{\mathsf T}\mid s]=(1-q)I/N+q ss^{\mathsf T}.
$$

第二式仅在 $N\ge2$ 使用。写 $r=s\cdot s'$，其密度正比于 $(1-r^2)^{(N-3)/2}e^{\beta r}$。有 $0<t=\mathbb E r<1$。$q=(N\mathbb E r^2-1)/(N-1)>0$，由 $\beta>0$ 时 $|r|$ 按递增权 $\cosh(\beta |r|)$ 偏置得到。对 $(1-r^2)^{(N-1)/2}e^{\beta r}$ 分部积分并微分均值得

$$
 q=1-\frac{N t}{\beta},\qquad
 t'=1-\frac{(N-1)t}{\beta}-t^2.
$$

以下是逆核计算需要的加强。令 $s_*=q/t$、$\delta=(t-s_*)/(1-t^2)$，则

$$
 \frac{1}{N-1}\le\frac{\delta}{s_*},
 \qquad t\delta\le\frac{1}{N-1}.
\tag{2}
$$

第二式等价于 $Nt^2-1\le (N-1)q$，即 $\mathbb E r^2\ge t^2$。第一式等价于 $q\le (N-1)t^2/(N-t^2)$，也即

$$
 A(\beta)=\beta(1-t^2)-Nt+t^3\le0.
$$

在零点附近，由上面的微分方程和 $t(0)=0$ 的解析性，

$$
 t=\beta/N-\beta^3/[N^2(N+2)]+O(\beta^5).
$$

当 $N>2$ 时 $A=(2-N)\beta^3/[N^3(N+2)]+O(\beta^5)<0$。当 $N=2$ 时多取一项 $t=\beta/2-\beta^3/16+\beta^5/96+O(\beta^7)$，得 $A=-\beta^5/192+O(\beta^7)<0$。若有正零点，则在该处 $\beta=t(N-t^2)/(1-t^2)$，$t'=(1-t^2)^2/(N-t^2)$。因而

$$
 A'=\frac{(1-t^2)t^2(2-N-t^2)}{N-t^2}<0 ,
$$

与从负侧第一次到达零矛盾。这证明 (2)。

## 三条臂

固定三条外腿 $a,b,c$，以树上三者的中位点 $o$ 为根，允许零长度臂。令 $D$ 是三条根到外腿的路径之并，$v=v(i)$ 是 $i$ 在 $D$ 上的最近点。记 $Q_{xy}$ 为唯一路径上各边 $q_e$ 的乘积，$G_{xy}$ 类似地是各 $t_e$ 的乘积，空积为 $1$。置 $B=G_{oa}G_{ob}G_{oc}$。则对 $N\ge2$ 有

$$
 K_{iabc}= B G_{iv}\left( 2 G_{ov}
   -\frac{2(N-1)}{N+2}\frac{Q_{ov}}{G_{ov}}\right).
\tag{3}
$$

先条件化 $s_v$ 可将 $i$ 换为 $v$，付出因子 $G_{iv}$。若 $v$ 在 $a$ 臂上，给定 $s_v,s_o$ 后，其余外腿各沿一条互不交的臂由条件均值给出。单点四阶矩为 $3N/(N+2)$，因此

$$
 \mathbb E[X_v^2 X_o^2]=1+\frac{2(N-1)}{N+2}Q_{ov}.
$$

四点矩为上式乘 $G_{va}G_{ob}G_{oc}$，Wick 和为 $(1+2G_{ov}^2)$ 乘相同因子。相减即为 (3)。$N=1$ 时 $X_v^2=X_o^2=1$，所以 $K_{iabc}=2B G_{io}$，已有 $T_{vabc}=2B1_{v=o}$。这也可由 Ising 的树图切换直接读出。

## 逆核

置 $S_i=G_{iv(i)} Q_{ov(i)}/G_{ov(i)}$。由 (3) 只需证明

$$
 (G^{-1}S)_o\le\frac{N+2}{N-1},\qquad
 (G^{-1}S)_v\le0\quad(v\ne o).
$$

沿父子边取线性创新 $X_v-t_v X_{p(v)}$，它们与根及彼此正交，方差 $1-t_v^2$。故对任意实向量 $z$，

$$
 z^{\mathsf T}G^{-1}z=z_o^2+
    \sum_{v\ne o}\frac{(z_v-t_vz_{p(v)})^2}{1-t_v^2}.
$$

不在 $D$ 内的边，其子值恰等于 $t_v$ 乘父值，无贡献。在 $D$ 内，设 $s_{*,v},\delta_v$ 是第 $v$ 条父子边的单边参数。根处读数是 $1+\sum_{v:p(v)=o, v\in D} t_v\delta_v$，至多 $1+3/(N-1)$。任一非根臂点 $v$ 至多有一个仍在 $D$ 的子点 $w$。以 $S_v$ 除其读数，得

$$
 -\delta_v/s_{*,v}+t_w\delta_w\le0
$$

其中若无 $w$，第二项取零。结论即从 (2) 得到。

## 离开树后

即使在两点 Ising 链 $0<t<1$，对固定其余两腿 $a,b$ 各取一个端点，余下矩阵为

$$
 K_{\cdot\,\cdot\,ab}=2t\begin{pmatrix}1&t\\t&1\end{pmatrix}=2tG.
$$

故两条腿同时逆变换后为 $2tG^{-1}$，非对角为负。单腿结论无法直接迭代到同时处理有符号的两个测试。

另有一个适用于一般三价 Ising 图的精确归约。设 $i$ 有三个邻居构成 $A$，记 $P$ 为向全部单自旋的 $L^2$ 线性投影。写

$$
 \theta_i=\sigma_i-\tanh(\textstyle\sum_{j\in A} J_{ij}\sigma_j)
          =\sigma_i-\textstyle\sum_{j\in A} c_j\sigma_j+d\,\sigma_A,
 \qquad \sigma_A=\prod_{j\in A}\sigma_j.
$$

$d\ge0$。确实，奇函数的三变量 Walsh 展开只有一次和三次项，三次项是相对于第三个符号的半差
$[\tanh(v+J)-\tanh(v-J)]/2$
关于另外两个符号乘积的系数，其中 $v$ 是另外两项之和。该半差是 $|v|$ 的递减函数，故三次系数非正。又 $\theta_i$ 与其余自旋决定的全部观测正交，故 $P\theta_i=\mathbb E[\theta_i^2]\sum_j(G^{-1})_{ij}\sigma_j$。对 $i$ 不在另一个三元组 $B$ 内时，取内积得

$$
 T_{iB}=\frac{d}{\mathbb E[\theta_i^2]}\,
  \mathbb E[((I-P)\sigma_A)((I-P)\sigma_B)] .
$$

若 $B$ 含重复点，先把重复点成对约去。这个投影剩余内积在 $A=B$ 时自动非负，但一般图上对不同三元组的符号没有在此证明。树上的[任意分量单泡估计](../../sector/tree.md)另用叶消元证明，本页只给出单腿正性，并未由它推出含环图上的单泡下界。
