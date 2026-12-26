# 用趋零的盒质量变化选择经验热密度

**研究推导，待复核。** 取[折点选择](coexist.md)或[二次源次梯度选择](face.md)的一份周期聚点 $\nu$，$b$ 是目标齐次质量。假设 $r_-=P'_-(b)<P'_+(b)=r_+$。记
$$
       R_Q=-\frac{T(\mathbf1_Q)}{2e |Q|},\qquad
           R=\lim_{Q\uparrow\mathbb R^3} R_Q
                     \quad\text{于 } L^2(\nu).
$$
依[空间平均约束](face.md#空间平均的约束)，$R\in[r_-,r_+]$ 几乎处处，$\mathbb E_\nu R=r_\nu$。若只有离散周期平移对称，沿整周期盒取极限即可。$R$ 在该周期平移群及所有盒壁反射下不变，因固定平移或反射改变的边带读数除以体积后在 $L^2$ 趋零。

## 结论

若 $\nu(R=r_\pm)>0$，则
$$
        \boxed{\qquad
          \nu(\,\cdot\,\mid R=r_\pm)=\mathbb P_{b\pm}.
               \qquad}                                             \tag{1}
$$
等式针对整份热场与磁通联合律。进而
$$
 \begin{aligned}
      \operatorname{Var}_\nu R
        &\le(r_\nu-r_-)(r_+-r_\nu),\\
      \text{等号成立}\quad&\Longleftrightarrow\quad
         \nu=\frac{r_+-r_\nu}{r_+-r_-}\mathbb P_{b-}
              +\frac{r_\nu-r_-}{r_+-r_-}\mathbb P_{b+}.
 \end{aligned}                                                       \tag{2}
$$
因此要证明所有周期共存律均是两态混合，足以把长距离经验热密度的方差推到上界。若有一条严格不等式，经验密度就以正概率落在开区间内。两种情形目前都没有排除。

## 有界的经验密度倾斜

对任意实 $\gamma$，令
$$
     \nu_\gamma=\frac{e^{\gamma R}}{\mathbb E_\nu e^{\gamma R}}\nu
           =\lim_{Q\uparrow\mathbb R^3}
                 \mathcal L_{\gamma\mathbf1_Q/|Q|}\nu .            \tag{3}
$$
右边局部改权的密度在 $L^p(\nu)$ 对所有有限 $p$ 收敛。确实由[经验盒指数矩 (5)](face.md#空间平均的约束)取 $x=\lambda/|Q|,\ z=0$，
$$
          \log\mathbb E_\nu e^{\lambda R_Q}
                 \le |Q|\big(P(b+\lambda/|Q|)-P(b)\big),
$$
对固定实 $\lambda$ 的两符号都有一致界。结合 $L^2$ 收敛即得 (3)。特别这是把**连续律上的局部**质量改变量取为 $\gamma/|Q|$ 再扩大盒子。没有将其替换为有限格总环面的同一漂移。

在这个有序族上，
$$
            \frac{d}{d\gamma}\mathbb E_{\nu_\gamma}R
                            =\operatorname{Var}_{\nu_\gamma}R .
$$
若 $R$ 不恒定，则 $\gamma\mapsto\mathbb E_{\nu_\gamma}R$ 严格递增实解析，值域恰为 $R$ 的本质下、上确界之间的开区间，因 $R$ 有界且每个端点邻域均有正概率。$\nu_\gamma$ 保持原周期对称性，所以该期望也由任一单盒的负热密度期望读出。任意两个 $\gamma$ 取共同 $Q$ 时是逐站有序改权，因此热场随机序、磁通方差序和两个[正核](quadratic.md#两参数的副本比较)在整个族上成立，允许再加同一有界紧支质量表。

## 条件端态的识别

取任意 $c_-<b<c_+$ 是 $P$ 的可微点。对每个固定 $\gamma$，在 (3) 中令 $Q$ 足够大，使修改后的质量表严格落在 $(c_-,c_+)$。回到形成 $\nu$ 的原有限格列，使用相同的趋零周期二次源，在两侧分别放 $c_-,c_+$。由[可微点稳定性](endpoint.md#结论)，两端的联合极限为 $\mathbb P_{c_-},\mathbb P_{c_+}$。中间的改权因 $Q$ 固定可直接取两次极限。故 $\nu_\gamma$ 的所有比较都可被这两份律夹住，亦可先加同一局部质量改变量。夹逼及正核都传到 $Q\to\infty$。这里的夹逼只用径向有序读数和磁通特征函数的确定方向。

若 $R=r_+$ 有正概率，令 $\gamma\uparrow\infty$，则 $e^{\gamma R}/\mathbb E_\nu e^{\gamma R}$ 有固定的上界，逐样本趋于该事件的归一指标。负侧端点用 $\gamma\downarrow-\infty$。因此条件律 $\nu_\pm^*$ 仍满足上面的比较及共同局部改权后的正核。它的单盒热均值分别是 $-2eD^3 r_\pm$，由有界密度和 $R_Q\to R$ 得出。

取相应一侧的 $c_\pm\to b$，与 $\mathbb P_{b\pm}$ 比较，热场均值在每个盒恰相同。因此按[有序热场边缘的识别](endpoint.md#近零二次源的比较)得到热场同律。由[零向量公式](../gauge/pair.md#热场相同时的精确恒等式)，两份磁通特征函数之比在任意共同的局部改权下恒定。给两份都加 $-b\mathbf1_\Lambda$。在上面的两端比较中，$\mathbb P_{c_\pm}$ 此时耗尽到 $\mathbb P_{c_\pm-b}$，只须取 $c_\pm$ 足够近，使两个目标都在零的有隙邻域。由[有隙回归](../gauge/return.md#结论)先送 $\Lambda\uparrow\mathbb R^3$，再令 $c_\pm\to b$，两端都给 $\mathbb P_0$。中间两份磁通特征函数也趋同，且极限严格正，所以原比值为一。乘回相同的热场矩母函数即得所有联合源相同，证明 (1)。这一证明没有假设条件律本身来自另一条齐次周期序列。

## 两态混合的判据

方差上界的差恰为
$$
       (r_\nu-r_-)(r_+-r_\nu)-\operatorname{Var}_\nu R
                     =\mathbb E_\nu[(R-r_-)(r_+-R)]\ge0 .
$$
等号时 $R$ 只取两个端值，由 (1) 和均值直接给 (2) 的混合式。反过来，在两个端态上 $R$ 各自等于对应端值，这也由经验密度的区间界和均值单独给出。故上述混合确实取等。

在两端都出现的情形，可把左、右端事件上的子测度从 $\nu$ 分出，余下的正测度由 $r_-<R<r_+$ 承载。若其质量为零，则 (3) 中正端态权重由
$$
              \frac{p_+ e^{\gamma r_+}}
                   {p_-e^{\gamma r_-}+p_+ e^{\gamma r_+}},
       \qquad p_\pm=\nu(R=r_\pm)
$$
精确给出。若 $\nu$ 在两端都有原子且另有中间质量，(3) 仍分别趋向两端相，但中间权重须保留完整的 $R$ 分布。
