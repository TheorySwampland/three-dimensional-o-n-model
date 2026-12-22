# 有序点返回长度的精确尾和弱场截止

固定三维最近邻单位球面模型有序点，$2\le N<\infty$。依[开链定标](wiener.md)写
$$
     d=3\beta\nu(X_0 X_{\mathbf e_1}-Y_0Y_{\mathbf e_1}),\quad
        \alpha=m/(2d),\quad D=\rho/(2d),\quad a_0=\nu(X_0^2-Y_0^2).
$$
$X$ 为磁化轴，$Y$ 为一个横轴。对齐次场 $h X$ 的正场体极限或严格零场选向态，用 $k$ 计格步，考虑两份有限测度
$$
 \begin{aligned}
    P_h(k)&=\mathbb E_h\sum_{L:\,|L|=k} n_0(L),\\
    Q_h(k)&=N\sum_{\gamma:0\to0,\,|\gamma|=k}w_h(\gamma) ,
 \end{aligned}
$$
$L$ 只计无场腿的有限闭环。$w_h$ 用[实际背景的有限路权](../../phase-diagram/return.md#抽掉一条带标签的路)，$Q_h$ 包括零步。以下为研究证明，待复核。

## 结论

令 $\alpha R^2 h_R\to a\in[0,\infty)$。取 $(B_h,b)$ 为 $(P_h,1)$ 或 $(Q_h,a_0/d)$，记
$$
                   c_b=\frac{N b}{2(4\pi D)^{3/2}} .
$$
在 $(0,\infty)$ 上有
$$
 \boxed{\qquad
       R\sum_k B_{h_R}(k)\,\delta_{k/R^2}(dt)
                       \longrightarrow c_b e^{-a t} t^{-3/2}\,dt .
       \qquad}                                                       \tag{1}
$$
收敛包括每个 $[u,\infty)$ 的质量，$u>0$。$a>0$ 时允许乘任意固定非负次幂 $t^p$ 再在此区间积分；$p>1/2$ 时还可积分到零。特别在严格零场，
$$
               \sum_{k\ge l}B_0(k)\sim 2c_b/\sqrt l .
$$
这里给出的是尾和，未把它逐步相减。对返回级数和格步惩罚，有不限制相对比例的等价式
$$
 \boxed{\quad
        \sum_k B_0(k)-\sum_k B_h(k)e^{-u k}
                       \sim 2\sqrt\pi\,c_b\,\sqrt{\alpha h+u},
             \qquad h,u\ge0,\quad 0<h+u\to0 .
        \quad}                                                       \tag{2}
$$
还有对每个固定 $p>1/2$，
$$
       \sum_k k^p B_h(k)e^{-u k}
                   \sim c_b\Gamma(p-1/2)(\alpha h+u)^{1/2-p}.        \tag{3}
$$
这把[零场的同阶估计](diffusion.md#长度奖励在零处的单侧大小)补到两分量并给出系数。$h$ 改变整张图的背景，$u$ 只改所读路径的权；在这里两者的首阶合并为同一个杀死率。尚未将这两种改动之一等同于改变逆温。

## 一　有根的占用

沿[开环计数 (3)](../../phase-diagram/length.md#二开环与一次额外访问)，$k>0$ 时有
$$
               Q_h(k)=\mathbb E_h\sum_{L:\,|L|=k}
                                  \frac{2n_0(L)}{N+2n_0}.
$$
此式只用一根横轴，正场图亦然。保留零步则
$$
     \sum_k Q_h(k)=N\nu_h Y_0^2,\qquad
     \sum_k P_h(k)=3N\beta\nu_h(Y_0Y_{\mathbf e_1}) .
                                                                    \tag{4}
$$
前式由两标签相接，后式由横色格边计数。固定端点的路长截断用[全分量步数尾 (1)](../arm/visit.md#结论)。

取非负紧支光滑 $f$ 满足 $\int f=1$。在参考点移到各格点后按 $R^{-2}f(x/R)$ 求和，根据[两种访问](../residual/share.md)，(1) 左边对有界连续 $\varphi$、支在 $[u,\infty)$ 的积分，是
$$
       (1+o(1))\mathbb E\sum_L V_L(f)_i\,\varphi(|L|/R^2),
                      \qquad i=1,\ 2
$$
中相应的一项。先限 $\operatorname{diam} L\le BR$。对仍有贡献的 $L$，取在 $f$ 支撑的 $B+2$ 邻域为一的光滑大窗 $w$，则 $l_L(w)\ge u$。外部的直径尾按[布朗环汤第二节](../residual/soup.md#二没有额外的平方质量)总费用 $O(1/B)$。因而可不作直径截断而在上述和只读 $l_L(w)>u'$，$0<u'<u$ 避开参考原子，误差仍至多 $C/B$。在这个门槛上用[逐环份额 (1)](../residual/share.md)及计数二阶矩，把 $V_L(f)_i$ 换成 $b l_L(f)$。再用[逐环占用及总时长](../residual/soup.md#结论)并放大 $B$ 即得极限
$$
        \frac{N b}2\int \ell(f)\,\varphi(\ell(1))\,\mathcal L_a(d\ell)
           =\frac{N b}2\int_0^\infty
                     e^{-at}(4\pi Dt)^{-3/2}\varphi(t)\,dt .
$$
最后利用按环时刻循环平移，$f$ 的空间积分为一，因子 $t$ 消掉强度中的 $1/t$。这给 (1) 的有界测试部分，门槛端点由极限无原子得到。

## 二　大长度的矩

由[统一步数尾 (5)](diffusion.md#局部高占用的代价)，两份测度都满足 $\sum_{k\ge l} B_h(k)\le C/\sqrt l$，故在 (1) 上靠近零的 $t^p$ 积分至多为 $C_p\epsilon^{p-1/2}$，$p>1/2$，$0<t\le\epsilon$。

现在令 $a>0$，以 $\mathcal M_h$ 记 $P_h$ 背后的按原点访问取根测度，并以 $D_0$ 记环从根出发的最大距离。对任意 $j>0$、$B\ge2$，
$$
              \mathcal M_{h_R}(D_0> B R)\le C_j R^{-1} B^{-j}.
                                                                    \tag{5}
$$
确实删去一次邻边副本并用[镜面上界](../arm/visit.md#只观察六张平面)即可上控为常数乘 $K_{h_R}(\lfloor BR/4\rfloor \mathbf e_1)$，$K_h$ 为横向二点。此轴向值有 (5) 的右边。由[位移尾 (3)](../../continuity/warm.md#足够快的位移尾)，距离至少 $BR/8$ 的核总和不超过 $C_j R^2 B^{-j}$，任意 $j$ 均可。由[反射差分 (5)](../../continuity/crossover.md#一谱的局部紧性)邻步差至多 $C/(BR)^2$。若轴向核为 $\theta/(BR)$，在边长 $c\theta BR$ 的邻域内仍至少为其一半，$\theta$ 有界。计入中心点时点数至少为 $c'(\theta BR)^3$。与总和比较后调大 $j$ 给 (5)。

对 $S\ge R$，令 $V_S$ 为所取环在 $Q_S$ 的访问数，有
$$
             \int V_S^q\,d\mathcal M_{h_R}\le C_q S^{2q-1}
                                        \qquad(q\ge1).              \tag{6}
$$
对根在 $Q_S$ 平均后只需上控 $C S^{-3}\mathbb E\sum_L V_{2S}(L)^{q+1}$。按[删量矩 (3)](../residual/dose.md#二删量的紧性和矩)的首式，以尺度 $S$ 及共同大窗计算即得。说明这里即使 $h_R S^2$ 很大也可用同一常数。单色的中心化键能在尺度 $S$ 的 $S^{-2}$ 窗有任意固定阶矩界，由[旋转估计 (1)](../ordered/rotation.md)第二行，因为共同旋转一次为奇。每一色有限环计数的边缘都可用原图的一根横色读取，格边微分的高次接触项仍有界。故两色差的矩界不需要场与尺度可比。点访问用稍大一层的边窗上控。这个论证不用两个不同的原横轴。

在 $D_0\le R$ 用 (6)，在 $B R<D_0\le2 B R$ 的二次幂壳用 (5) 及 (6) 的 $2q$ 次经 Cauchy 求和，得到
$$
                     R\sum_k (k/R^2)^q P_{h_R}(k)\le C_q
                                      \qquad(q\ge1).
$$
因此用更高阶截尾即可在大长度端取任意固定阶矩，$Q$ 也一样。

## 三　真实弱场和单路惩罚

由[局部响应 (2)](../ordered/response.md)用于 (4)，
$$
              \sum_k(B_0(k)-B_h(k))
                    = 2\sqrt\pi\, c_b\sqrt{\alpha h}+o(\sqrt h).
                                                                    \tag{7}
$$
核对常数。上述两个读数在方向 $n$ 上的均值，分别是常数加 $N d (Y\cdot n)^2$、常数加 $N a_0 (Y\cdot n)^2$，此处 $Y$ 表横向单位轴。在 $e_X$ 的球面 Laplace 值为 $2N b d$。所以降幅系数为 $N b d(m/\rho)^{3/2}/(4\pi m)=2\sqrt\pi c_b\sqrt\alpha$。这一步计入了全部长度，包括返回的零步项。

取 $R=(\alpha h+u)^{-1/2}$，沿子列令 $\alpha h R^2\to a\in[0,1]$。在 (7) 外增加的降幅乘 $R$ 后，由 (1) 及第二节的小长度估计趋于
$$
       c_b\int_0^\infty (e^{-a t}-e^{-t})t^{-3/2}\,dt
                             =2\sqrt\pi c_b(1-\sqrt a).
$$
这给 (2)。相同定标直接给 (3)，在 $a<1$ 的大长度部分用正的指数惩罚和统一步数尾，$a=1$ 则用第二节的大长度矩。所有子列给同一系数。
