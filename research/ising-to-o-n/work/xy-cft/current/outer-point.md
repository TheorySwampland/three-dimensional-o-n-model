# 预定一个格点起点后的出盒检验

**条件推论，研究推导待复核。** 保留[漏一块盒外区域的严格差](outer-gap.md)的假设和非单质量磁谱。下面将该文的普通桥从两端使用同一固定体窗改为点到点，并允许预定起点。采用点积核 $C=2c$、$D_R=R^3 X_R$，记 $a_R=X_R/R^3$。取同一对有界坐标开盒 $\bar B\subset B'$ 和闭壳 $T=\bar B'\setminus B$，固定 $x_0\in B$。仍记 $B_R$ 为开盒对应的原格自由图。

存在 $x_0$ 的开邻域 $V\Subset B$、固定非负 $b\in C_c^\infty(T^\circ)$ 和常数 $\epsilon,\rho_0>0$。写 $\tilde b_R(i)=R^{-3} b(i/R)$。对任意固定 $0<\rho<\rho_0$ 和**每个** $x/R\in V$，只要 $R$ 充分大，就有至少 $\epsilon(\rho R)^3$ 个格点 $z$，满足
$$
 \begin{aligned}
    &\epsilon\rho R\le |z-x|_\infty\le 2\rho R,\qquad
                       G(y,\tilde b_R)\ge G(y,z)+\epsilon a_R
                                           &&(y/R\in T),\\
    &G(x,z)-G_{B_R}(x,z)
                       \ge G(x,\tilde b_R)+\epsilon a_R . &&
 \end{aligned}                                                       \tag{1}
$$
这些结论共同的正数 $\epsilon$ 不依赖 $\rho$。特别可先让 $R$ 增大，再把终点所处的相对半径 $\rho$ 取到任意小。没有对斜对角的自由图磁矩预设连续性。

记 $\mu_{xz}$ 为未归一普通桥，$E$ 为出盒事件，$y$ 为首次越出 $B_R$ 的停点，$q$ 为未读该点停留时的剩余平方半径，$H^q$ 含两腿的剩余半径。还可使这些 $z$ 同时满足
$$
      \mu_{xz}\{ E,\ H^q(y,\tilde b_R)
                                \le (1-\epsilon) H^q(y,z)\}
                                                   \ge\epsilon a_R . \tag{2}
$$
在 (2) 中还可加上任意预定 $L<\infty$ 下的一项限制
$$
              \frac1{D_R}\sum_{i,j\in Q_{LR}}
                               (G(i,j)-H^q(i,j))=o(1)              \tag{3}
$$
即取趋零的确定上界，允许依赖 $\rho,L$。这些普通桥可在每个 $R$ 先取充分大的有限自由盒，或按穷竭下极限理解。按 $G(x,z)$ 归一的概率下界可依赖 $\rho$。

## 增益在内窗收缩时不消失

记 $F_0(y)=C(y-x_0)$ 于 $T$。如[固定正壳窗](outer-gap.md#一枚固定正壳窗)，取支在闭壳的有限非负测度 $\mu$ 最大化 $2\int F_0\,d\mu-C(\mu,\mu)$，记最大值为 $M$，则
$$
                  C(\mu,\mu)=\int F_0\,d\mu=M .
$$
还有 $C*\mu\ge F_0$ 于闭壳每一点。该文的[短锥证明](outer-gap.md#把不等式传到壳的每一点)可先作用于趋向 $x_0$ 的平滑非负单位质量内窗。下面给出直接的局部读法，避免把 $F_0$ 当作全空间有界函数。在 $T$ 的一个固定邻域，$F_0$ 光滑。若 $F_0(y)>C*\mu(y)$，取支在该邻域的连续非负截断 $F_1\le F_0$，在 $y$ 附近与之相等。则 $F_1-C*\mu$ 上方有界，且在壳内几乎处处非正，按该文的 $p_t*C\le C$ 及短锥得矛盾。

对支在 $x_0$ 某固定小邻域的任意光滑非负单位质量 $f$，写
$$
          P_B(f)=C(f,f)-q_B(f),
$$
即全盒外线性预测的方差。固定 $\psi\in C_c^\infty(B)$ 在该邻域上一致为一。取[逆能量极大点](outer-gap.md#盒内的逆能量) $u_B\ge0$，以 $\mathcal A$ 表 Fourier 乘子 $1/\widehat C$。有
$$
                   1=\mathcal E(u_B,\psi)
                       =\langle u_B,\mathcal A\psi\rangle
                       \le\|u_B\|_1\|\mathcal A\psi\|_\infty .
$$
因乘子至多二次增长，最后的上确界有限。取一枚固定非零非负光滑紧支窗 $v$ 在 $\bar B'$ 外。[分离逆核 (5)](outer-gap.md#盒内的逆能量)的 Yukawa 积分可只保留一段有正 $\sigma$ 质量的紧正区间，故 $-\mathcal E(u_B,v)\ge c\|u_B\|_1$。以 $u_B+t v$ 试验，优化 $t$，增益有与 $f$ 无关的正下界 $\Delta$。取内盒光滑逼近后，对 $f-\mu$ 用同一变分试探，得到
$$
                  P_B(f)\ge 2 C(f,\mu)-C(\mu,\mu)+\Delta .
$$
当 $f$ 的支撑充分靠近 $x_0$，右边至少为 $M+3\Delta/4$，只用 $C*\mu$ 在 $x_0$ 处连续。这个比较没有把发散的点自能代入 $q_B$。

### 固定一枚外窗

对任意实 $p\in C_c^\infty(\mathbb R^3\setminus\bar B)$，在 $x_0$ 附近
$$
                   |\nabla (C*p)(x)|\le C_1\sqrt{C(p,p)} .          \tag{4}
$$
事实上以固定光滑截断在 $x_0$ 的小邻域外保留 $\nabla_x C(x-\cdot)$，在盒外取原值。它的 $H^1$ 范数一致有界，因为[质量表示](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)给出距零有间隙时一、二阶导数在远处分别为 $O(|y|^{-2})$、$O(|y|^{-3})$。该截断核的逆能量也一致有界，作 Cauchy 得 (4)。

用一个固定的单位质量光滑内窗作参照，(4) 表明 $(C*p)(x_0)$ 在 $C(p,p)=1$ 时一致有界，并且 $C(f,p)$ 在 $f$ 缩至 $x_0$ 时一致趋于此值。因此
$$
      \sup_p\{2(C*p)(x_0)-C(p,p)\}
                 =\lim_{f\to\delta_{x_0}} P_B(f)
                               \ge M+3\Delta/4 .
$$
确实两侧均可写成单位范数窗的线性读数上确界的平方。选一枚**固定实有号** $p$，使左侧花括号大于 $M+2\Delta/3$。它与 $\bar B$ 有正间隙，故可固定稍大盒 $B_+$，使 $\bar B\subset B_+$ 且 $p$ 仍在 $\bar B_+$ 外。

另由[壳内平滑](outer-gap.md#平滑与回到格点)，取固定非负 $b$ 使 $C*b>F_0$ 在 $T$ 一致严格成立，且 $(C*b)(x_0)<M+\Delta/8$。后一个要求可行，因为壳上逼近测度在 $x_0$ 的势收敛到 $M$，额外放大倍数可任意接近一。由连续性存在较小邻域 $V_0\Subset B$ 及固定 $\delta>0$，使
$$
 \begin{aligned}
             (C*b)(y)&\ge C(y-z)+4\delta
                              &&(z\in V_0,\ y\in T),\\
        2(C*p)(z)-C(p,p)&\ge (C*b)(w)+4\delta
                              &&(z,w\in V_0).
 \end{aligned}                                                       \tag{5}
$$
两窗起不同作用，$p$ 用于上界稍大盒的自由二点，$b$ 用于首次出盒后的终点替换。

## 平移到预先选定的起点

取较小邻域 $V\Subset V_0$，令 $\rho_0$ 足够小，使 $V$ 的 $3\rho_0$ 邻域仍在 $V_0$，$B$ 的 $2\rho_0$ 邻域在 $B_+$。固定支在单位内盒的光滑非负概率密度 $\chi$，对 $x/R\in V$ 取
$$
                h(i)=(\rho R)^{-3}
                               \chi\big((i-x)/(\rho R)\big).
$$
记 $\mathcal D_A(i,j)=G(i,j)-G_{A_R}(i,j)$，按双线性延拓。由[完整盒外预测](outer-local.md)在 $B_+$ 用预测窗 $p$，再用 (5) 第二行，
$$
              \mathcal D_{B_+}(h,h)
                       \ge G(x,\tilde b_R)+3\delta a_R              \tag{6}
$$
于充分大 $R$ 一致成立。这里 $h$ 已乘 $R^{-3}$，所以正规单位是 $a_R$。$\rho$ 固定时对移动的中心可取收敛子列，再以行和控制窗差。(5) 首行由[分离点收敛](../../ward/flux/chart.md#结论)和紧支平移族的势收敛给出 (1) 首行的势比较，适用于邻域内所有终点。

对 $i,j$ 在 $h$ 的支撑内，把 $i$ 移到 $x$，整个稍大盒同移后仍含 $B_R$。按 Ginibre，
$$
        \mathcal D_B(x,x+j-i)\ge\mathcal D_{B_+}(i,j).
$$
以 $h(i)h(j)$ 平均，左边各终点的系数总和趋于一，单项至多 $C(\rho R)^{-3}$，终点都在 $Q_{2\rho R}(x)$。又有一致界
$$
            0\le\mathcal D_B(x,z)\le\mu_{xz}(E)\le C a_R            \tag{7}
$$
于这些终点。第一上界由留盒步列比较，第二上界用[单面命中的镜像界 (2)](../drift/image.md#不损失的方向)对六个面求和，每个镜像距离至少为固定正倍 $R$。此界包括 $x=z$。由 (6)–(7)，至少 $c(\rho R)^3$ 个终点满足
$$
             \mathcal D_B(x,z)\ge G(x,\tilde b_R)+2\delta a_R .
$$
删去 $|z-x|_\infty<c'\rho R$ 的点仍可保住一半，取 $c'$ 足够小即可。这证明 (1)。

## 每个所选终点的真实前缀

由[换终点 (10)](outer-gap.md#首次出盒的真实余图)的相同分解，
$$
              \int_E \frac{H^q(y,\tilde b_R)}{H^q(y,z)}
                               \,d\mu_{xz}=G(x,\tilde b_R) .
$$
由 (1) 次行及 (7)，取足够小的固定 $\eta>0$，比值大于 $1-\eta$ 的部分质量至多 $G(x,\tilde b_R)/(1-\eta)\le\mu_{xz}(E)-\delta a_R$。故有 (2)。各处均可先取足够大自由盒，终点数在固定格距上有限，(7) 的事件也可按[留域步列的耗尽](../drift/image.md#不损失的方向)传递。

最后证同时保留 (3)。写 $q_{\rm end}$ 为整条桥删时后的剩余表，置
$$
       F(x,z;i,j)=\int\big(G(i,j)-H^{q_{\rm end}}(i,j)\big)
                                                     \,d\mu_{xz}.
$$
它逐点非负，过自由耗尽后的值平移不变。确实对 $i,j$ 两点极化[指定配偶公式 (2)](../row/adjust.md#两根可以分开)，右边只含初图二、四磁矩。以固定非负光滑大窗盖住 $Q_{(L+C)R}$，由[两项跨窗 Wick 消去](outer-gap.md#首次出盒的真实余图)，
$$
           \sum_{x,z,i,j\in Q_{(L+C)R}}F(x,z;i,j)=o(D_R^2).
$$
这里 $C$ 可取足够大以容下所选起点、终点及半径 $R$ 内全部共同平移。对给定 $x$，保留该点出发的和及其全部这些平移，得到一致的
$$
       \frac1{(\rho R)^3a_R}
           \sum_{z\in Q_{2\rho R}(x)}\int
                   \frac1{D_R}\sum_{i,j\in Q_{LR}}
                    \big(G(i,j)-H^{q_{\rm end}}(i,j)\big)
                                     d\mu_{xz}=o_\rho(1).           \tag{8}
$$
因为平移数 $\asymp R^3$ 且 $D_R=R^6 a_R$。任一前缀的损失只会更小。用 (8) 依次对终点和桥用 Markov，不超过 $o_\rho((\rho R)^3)$ 个终点例外，其余终点在 (2) 中去掉不满足 (3) 的桥只损失 $o_\rho(a_R)$。统一缩小 $\epsilon$ 即得结论。

因此只要在一个预定起点和趋近它的任意小固定相对半径上，能排除正体积比例的终点同时出现 (1) 首行的全壳势比较与 (2)–(3) 的停点反向比较，即可排除该列的非单质量。这里没有要求同一个终点序列适用于所有 $\rho$，也未将 (8) 用作停点行的一致界。
