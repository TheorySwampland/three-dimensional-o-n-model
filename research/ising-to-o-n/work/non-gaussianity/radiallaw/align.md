# 平面上双荷预测的强收敛

**研究推导，待复核。** 取[小窗远盒命中](hit.md)的全部条件和 $a,\tau,\theta,p=p_r$。令 $r\ll s$，镜面为第一坐标 $s$ 的整格面，反射 $p'$，记 $d=G(2e_1)=1/2$，这里 $e_1$ 是空间坐标。另假定
$$
                   \tau/\theta=c_s/c_r\longrightarrow\lambda>0 .
$$
$\mathcal F$ 为整张镜面的真实自旋，$M=\theta^{-1/2}\mathbb E[\mathbf S_p\mid\mathcal F]$，$D=\tau^{-1}\mathbb E[\operatorname{tf}(\mathbf S_p\mathbf S_p^{\mathsf T})\mid\mathcal F]$。仍先取热力学极限。也可在有限偶周期图同时给出对侧周期镜面，按每个固定尺度先取足够大的周期并对角化。

## 结论

$$
 \boxed{\ \ \lim_{j\to\infty}\limsup_s
   \mathbb E\left|D-\frac a2\operatorname{tf}(\mathbf F_j\mathbf F_j^{\mathsf T})\right|^2
                 =0,\qquad
        \frac{\langle z_p^2\bar z_{p'}^2\rangle}{\tau^2}
                   \longrightarrow \frac{a^2}2 d^2 .\ \ }          \tag{1}
$$
这里 $|D|$ 用矩阵 Hilbert–Schmidt 范数，$\mathbf F_j$ 是下述按 Poisson 密度截断的平面磁预测。由[外点替换 (2)](point.md#结论)，该正比例分支有 $a=2$。确实对 $w$ 在 $s$ 级正距处，
$$
    \frac{\langle\bar z_w^2 z_p^2\rangle}{b_s^2/b_r}
            \longrightarrow 2\alpha G(w/s)^2
$$
按收敛的 $w/s$ 理解，与[收缩式 (1)](contract.md#结论)比较即可。特别 $z_p^2$ 在真实镜面上的预测，在除以 $\theta$ 后可由 $\lambda$ 倍平面线性磁预测的平方作二阶逼近。式 (1) 本身未将 $\lambda$ 限制到一。

## 整面磁预测

整面上的平滑磁窗写为
$$
         X(F)=\frac1{s^2\sqrt{g_s}}\sum_{u\in\mathbb Z^2}
                         F(u/s)X_{(s,u)} ,
$$
$F$ 为实光滑紧支窗。它们的联合极限是牛顿磁场在该面的相应读数，有全部固定阶矩收敛。确实普通二点用分离核和短距可积性，因[普通逐腿界](../summable/weak.md#一对近邻的可和性)允许在内纪录上用一个小于二的指数，即 $g_j/g_s\lesssim (s/j)^\beta$ 于 $j\le s,\ \rho<\beta<2$。其余固定阶也可先作一份很薄的三维平滑再用 W。普通点分裂积分的二阶误差随厚度趋零，高矩由普通实色 Wick 上界控制。平面磁窗之间的核为 $G((0,u-v))$。

令 $m$ 为连续原点向整面的普通磁预测，每轴方差为 $d$。其各坐标可由平面上的非负紧支光滑窗逼近，母核为 Poisson 密度
$$
                         \frac1{2\pi(1+|u|^2)^{3/2}} .
$$
这是因为该密度产生的势在面上等于 $G((1,u))$，自能为 $G(2e_1)$，截断取极限即可。格点的 $M$ 满足每轴
$$
      \mathbb E M_X^2=V(p,p')/\theta\longrightarrow d,\qquad
      \mathbb E M_X X(F)\longrightarrow\int F(u)G((1,u))\,du .
$$
前式由整面条件独立及反射，后式由普通核。因此 $M$ 由同一批平面窗作二阶逼近。把这批非负母窗按截断次序编号为 $j$，对全部轴的相应平面真实磁读数记为 $\mathbf F_j$。

## 预测平方的可积性

这里先给 $\|D\|_2$ 的一致可积性论证，更准确地说要证明 $|D|^2$ 一致可积。取 $0<\delta<1/8$，把整个 $p$ 的中心在半径 $\delta s$ 的格球上均匀平移，对 $D$ 作同一平均得 $D_\delta$。由[空带微分](../../continuity/prediction.md#跨空带的微分)和[两头小窗 (2)](window.md#结论)，
$$
                          \|D-D_\delta\|_2\lesssim\delta .
$$
这里可对反射平方在两端各作一次差分。固定 $\delta$ 时，$D_\delta$ 有固定四阶上界。去掉条件期望只增加四阶矩，逐项转到平面复二荷后用正标签与负标签之间的 Wick 上界。每次对两个位置之间的一条边，按 $g_s/g_r$ 除过的磁窗协方差至多
$$
          C\left(\frac{s}{r+|x-y|}\right)^\beta,\qquad
                               1<\beta<3/2 .
$$
远点用轴值比较，近点用普通 Cauchy，向内增长由二荷纪录的普通比较给出，取 $\rho<\beta<3/2$。亦可在 $[r,s]$ 直接用[整段的振幅匹配](bound.md#两个端点已足以保证中间尺度的条件)，此时指数一已足够。每个位置度数二，平方可积给全部封闭圈的积分上界。归一化额外只要 $(\theta/\tau)^4$，因本页 $\lambda>0$ 而有界。先固定 $\delta$ 再送它到零，就得 $|D|^2$ 的一致可积性。

对每个固定 $k$，还有
$$
       \limsup_s\mathbb E[|D|^2|\mathbf F_j|^{2k}]\le C_k
                                                              \tag{2}
$$
且上界不依赖 $j$。取有限组旋转平面的复二荷分量
$D_+=\mathbb E[z_p^2\mid\mathcal F]/\tau$ 控制 $|D|^2$。在 $|D_+|^2$ 中反射胶合，得到 $z_p^2\bar z_{p'}^2/\tau^2$。对每个被读实轴 $u$ 先选一批都包含 $u$ 的复平面。对应 $D_+$ 的实部给 $D_{uu}-D_{vv}$，虚部给 $D_{uv}$，随 $v$ 取 $u^\perp$ 的单位向量，已能线性恢复整份无迹 $D$，只需有限多个这样的 $v$。于是读该轴平面窗的 $2k$ 次时展开为复荷后仅用平面 Wick 界即够。每份小窗的同号腿不能同侧自配，每条跨小窗的普通二点付 $O(\theta)$，小窗与平面窗二点付 $O(\sqrt\theta)$，平面窗之间只付 $O(1)$，后两者的上极限常数由 Poisson 势有界给出。归一化只付有界的 $(\theta/\tau)^2$。由 (2) 和 $|D|^2$ 的一致可积性，乘以固定次数的 $\mathbf F_j$ 仍一致可积。

## 条件矩阵的方向

仿[小窗命中上界](hit.md#预测与命中上界)记 $U$ 为不接入真实边界标签的同色未连通链质量，置
$$
   R=\frac{\mathbb E[\mathbf S_p\mathbf S_p^{\mathsf T}
                         \mid\mathcal F]-U I}{\tau},
          \qquad e=M/|M| .
$$
于是 $\operatorname{tf}R=D$，$R\preceq (\theta/\tau)MM^{\mathsf T}$。在 $M=0$ 处任取方向 $e$。由同页 (5)，
$$
      \frac{\mu_{pp}\{\text{命中镜面}\}}\tau
       =\mathbb E\frac{\operatorname{tr}R}N
       \le\mathbb E\frac{e^{\mathsf T}D e}{N-1}.                    \tag{3}
$$
对偶周期图，左侧指至少命中两张周期镜面之一。取直角盒严格落在远侧开半空间，命中盒必命中镜面，按[小窗命中 (1)](hit.md#结论)逐次穷竭半空间，得到 (3) 左侧的下极限至少是 $ad/2$。确实开半空间中的磁预测可用薄平滑逼近上述平面窗，故预测方差下极限至少为 $d$。

任取 $D,M$ 及可数批 $\mathbf F_j$ 的联合极限，暂仍用同样符号。则 $M$ 是每轴方差 $d$ 的独立高斯向量，并且
$$
         \mathbb E[D\mid M]=\frac a2\operatorname{tf}(M M^{\mathsf T}).
                                                                    \tag{4}
$$
事实上固定 $j$ 的任意平面磁多项式可用于[物理插入式 (3)](hit.md#原图物理插入式)，先代以三维薄窗，误差按 $D$ 的二阶界处理。布朗势所给协方差正是这些磁窗与 $M$ 的协方差，故 (4) 先有对平面磁多项式的版本。$M$ 是其二阶闭包中的磁高斯，多项式稠密给出 (4)。由此 (3) 右侧趋于 $ad/2$。

(3) 中两端之差恰为 $-\mathbb E\operatorname{tr}_{e^\perp}R/(N-1)$。横截面半负定，故其矩阵范数趋于零，依概率成立。纵向元由 $D$ 及横向迹得紧。最后 $C=(\theta/\tau)MM^{\mathsf T}-R$ 半正定，$C_{ee}$ 紧而 $\operatorname{tr}_{e^\perp}C$ 依概率趋零，故交叉元也依概率趋零。于是同一联合极限中有
$$
                    D=\gamma\operatorname{tf}(MM^{\mathsf T})
                                                                    \tag{5}
$$
其中 $\gamma$ 为有限实随机变量；$M=0$ 的极限概率为零。这里用到了 $\lambda>0$。

## 同号 Rayleigh 固定长度

在任意一组复平面颜色内，以非负母窗取 $F=(\mathbf F_j^1+\mathrm i\mathbf F_j^2)/\sqrt2$。固定负源 $e^{\bar F}$，对四枚正标签以 $z_p,z_p$ 及 $z_{p'},z_{p'}$ 为两组，用[同号标签的逐枚比较](../reconnect/pin.md#钉点后的同号源)中的实稳定论证，直接在未钉点原图上用即可。反射对称给
$$
 \frac1{4!}\langle z_p^2 z_{p'}^2 \bar F^4\rangle
       \le \left(\frac1{2!}\langle z_p^2\bar F^2\rangle\right)^2 ,
$$
因为纯负源配分等于一，各项只留下荷平衡的一阶次。用两侧给定镜面的条件独立，除以 $\tau^2$，得到
$$
           \mathbb E[D_+^2\bar F^4]\le 6(\mathbb E[D_+\bar F^2])^2 .
                                                                    \tag{6}
$$
注意此处左边未对第二份 $D_+$ 共轭。

由 (2) 先取联合极限，再送 $j$ 到无穷，$F$ 趋向 $M_+=(M_X+\mathrm i M_Y)/\sqrt2$；在联合极限内 (2) 对全部 $j$ 仍有统一上界，故可传递乘积。由 (5) 知 $D_+=\gamma M_+^2$，由 (4) 及高斯矩得
$$
    \mathbb E[\gamma^2 |M_+|^8]\le 6a^2d^4,\qquad
    \mathbb E[\gamma |M_+|^8]=\frac a2\,24d^4,\qquad
    \mathbb E|M_+|^8=24d^4 .
$$
故 $\mathbb E[(\gamma-a/2)^2 |M_+|^8]=0$，从而 $\gamma=a/2$。再由 $|D|^2$ 的一致可积性以及固定磁高斯矩恢复，得 (1)。

## 反射范数下的真点替换

在上述镜面上
$$
      \boxed{\quad
         \left\|z_p^2-\frac1{\alpha b_r}z_0^2\right\|_{\rm refl}
                                =o(\tau) .
           \quad}                                                   \tag{7}
$$
直接展开反射平方后除以 $\tau^2$。小窗自项由 (1) 是 $2d^2$，交叉项各由[收缩式 (1)](contract.md#结论)是 $2d^2$，真点自项由二荷牛顿核也是 $2d^2$。这里用了 $a=2$，$\alpha=1/\sqrt2$。同理可在任意固定倍率的平面距离上替换。本页仍未给出 $c_s/c_r$ 趋于零时的同一误差界。
