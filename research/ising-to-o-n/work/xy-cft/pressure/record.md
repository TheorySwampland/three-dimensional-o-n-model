# 在一张真中面取临界数量的角

三维零场自由 XY 的 $\beta_\chi$，假设[非零全格距磁极限](../normalization.md)。写 $a_R^2$ 为全格自由态的单分量轴二点，$q=2\Delta$，由[严格端点](../endpoint/strict.md)有 $1<q<3/2$。标准柱曲率为 $\mathcal T_R$。以下为研究推导，待复核。

## 结论

若 $\mathcal T_R$ 无界，可选趋于无穷的纪录 $R$，使 $T=\mathcal T_R\to\infty$，且有如下性质。固定充分小的 $c_0>0$，令
$$
              N=\lfloor c_0/a_R^2\rfloor,\qquad l=R/\sqrt N .
$$
在标准柱的真中面 $J$ 上取任一互距至少 $l$ 的点表 $S$。整表的读数是每点**完整真实角度**。有固定 $\eta>0$，使
$$
 \boxed{\qquad
     \|\mathcal L_\alpha(s_S)-\mathcal L_0(s_S)\|_{\rm TV}
        \le C|\alpha| T^{(1-\eta)/2}+C e^{-R^\eta},
      \qquad
     \mathbb E|\mathbb E[H\mid s_S]|^2\le C T^{-\eta}.
       \qquad}                                                      \tag{1}
$$
$\alpha$ 是两端共同转角，$H=T^{-1/2}\mathbb E[F\mid J]$ 是[中面正态角得分](orbit.md)。两式的幂次取公共较小值。特别，给定这张表后，整条局部角似然平方根仍依概率弱收敛至 $h\mapsto\exp(hZ-h^2)$，$Z\sim N(0,1)$。

可取 $|S|\asymp N$，此时 $|S|a_R^2$ 有严格正常数上下界。在任意可能的严格指数范围都无须增厚到[薄层](slab.md)，也无须在同截面上改变柱长。这里选择了纪录，没断言任意纪录均有这项单层结论。

## 临界数量与曲率增速的相容性

写
$$
         \sigma=\limsup_{r\to\infty}
                       \frac{\log(1+\mathcal T_r)}{\log r}\in[0,1].
$$
上界用线性角插值。可选 $\mathcal T_R$ 的纪录使
$$
        T=R^{\sigma+o(1)},\qquad
        1+\mathcal T_j\le j^{\sigma+o(1)}
                           \quad(j\to\infty).                       \tag{2}
$$
$\sigma=0$ 时任取趋于无穷的纪录即可。$\sigma>0$ 时先取实现上极限的尺度，再替换为不超过它的最大曲率的首次出现位置，增大分子而不增大分母。第二个上界对所有尺度成立。

在[带对角的角提升](harmonic.md)中，以 $w$ 表给出相隔的 $l/4$ 小盒外真角后的单点谐波底数。仍可用[局部条件 (1)–(2)](lift.md#一个局部条件)，但在 $l$ 尺度用 (2) 的第二个界，得到
$$
               w^2\le l^{-q+\sigma(1-\delta)+o(1)}.
$$
这里 $\delta>0$ 是[一臂增益](../charge/soft.md)的固定指数。取
$\lambda=l^{-q+\sigma(1-\delta)+\epsilon}$，$\epsilon$ 充分小，$\lambda$ 与 $w^2/\lambda$ 同时按正幂趋零。

对取样表使用[单层计数](slab.md#薄层上的信息估计)。$G$ 为去端场后的零对角点积核，$\mathbf m$ 为实际纵磁化。于是
$$
       \max_i\sum_j G_{ij}\le C N a_R^2,\quad
       \operatorname{Tr}G^4\le C(N a_R^2)^4,\quad
       \operatorname{Tr}G^2\le C N a_l^4,\quad
       \|\mathbf m\|_2^2\le C N a_R^2 T^{1-\delta}.
$$
关键的对角余项用 $l=R^{1-q/2+o(1)}$ 算出
$$
 \begin{aligned}
 \frac{\lambda^2\operatorname{Tr}G^2}{T}
   &\le R^{\,q-[4q-2\sigma(1-\delta)-2\epsilon](1-q/2)-\sigma+o(1)}\\
   &\le R^{\,q(2q-3)+\sigma(1-q)+2\epsilon+o(1)} .
 \end{aligned}
$$
第一部分严格为负，第二部分非正。这正是要将**小盒上的曲率上界**和**同一列整柱的增长下界**一起用的地方。取 $c_0,\epsilon$ 充分小，由[带对角的角提升 (1)](harmonic.md#结论)，有一份角度近似律与原记录的总变差至多 $C e^{-R^{c_1}}$，转角 Fisher 至多 $C T^{1-c_2}$，用到 $1\le T\le CR$。旋转后仍是同一总变差误差，沿角积分得 (1) 首式。再用[真中面的一阶差商](table.md#中面得分本身)得到第二式，取 $|\alpha|\sqrt T$ 为 $T$ 的固定小负幂即可。最后用[高斯指数矩的唯一性](orbit.md#三高斯报告不能检出这一模式)。

## 与曲率有界的反向检验

因此若对每个这样的增长纪录列，在其中一条子列能选上面的临界点表，使归一化角得分的预测保留固定正比例的二阶矩，就排除无界标准柱曲率。也可改用两端共同转角 $h/\sqrt T$ 在点表上保留任意固定正总变差。当前尚无该反向估计。二点行和小在这里仅保证近似通道的上界，它没有给出中面任意非线性角函数对稀疏点表的可测性。
