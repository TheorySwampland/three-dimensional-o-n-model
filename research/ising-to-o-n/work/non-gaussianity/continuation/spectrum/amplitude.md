# 一层振幅的高斯比较与不对称似然门槛

**研究推导，待复核。** 在[单层实验](../trace/posterior.md#单层实验)的三、四分量假设与有限周期对角列上，允许把两次似然检验的门槛分开。其中一次检验可以在同一层已加了另一块实场的情形进行。这里不假定临界模型已经满足这些检验。

## 结论

用该文的两块 $J,I$，其维数为 $k,m\le2$，表 $r$ 记录第一层全图的 $J$ 块平方振幅，另一层记 $r'$。给定 $r$ 以后两块方向独立。用 $\pi_0$ 表示单层零场的表分布。对 $x,y\ge0$，用 $\pi_{x,y}$ 表示单层在场
$$
          (\sqrt x\, e_J+\sqrt y\,e_I)\cdot M/\eta
$$
下的表分布，两个方向各在对应块内取任意单位向量。令
$$
    \lambda_x=d\pi_{x,0}/d\pi_0,\qquad
    \sigma_y=d\pi_{0,y}/d\pi_0 .
$$
其中 $\lambda_x$ 增、$\sigma_y$ 减，$\pi_{x,y}$ 的密度为 $\lambda_x\sigma_y/c(x,y)$。由旋转对称，
$$
    c(x,y)=\exp\{p(x+y)-p(x)-p(y)\},\qquad
    p(x)=\log\mathbb E_0 e^{\sqrt x\,e_J\cdot M/\eta}.
$$
特别在每个固定紧矩形上一致有正下界，因 $0\le x/(2\eta^2)-p(x)\le x^2/8$，见[条件零点 (2)](../trace/score.md#条件角图的谱)。

**充分判据。** 取确定数列 $B_R>0$。只要
$$
 \boxed{\begin{aligned}
    \eta^2 B_R\lambda_x&\longrightarrow0
         &&\text{于 }\pi_{x,0}\text{ 概率，对几乎处处 }x>0,\\
    \lambda_x/B_R&\text{ 紧}
         &&\text{于 }\pi_{x,y}\text{ 下，对几乎处处 }x,y>0 ,
 \end{aligned}}                                                      \tag{1}
$$
则得到[精确极点压力](../planes/pressure.md#只需余迹在极点尺度下消失)，即
$$
    \eta^2\mathbb E_W(W-U)\to0,\qquad
    \frac{\eta^N}{D^N}\mathbb E e^W
       \to (2\pi)^{-N/2}\int_{\mathbb R^N}F(|u|^2)\,du .
$$

例如取 $B_R=\eta^{-a}$，$0\le a<1$。纯场的门槛由 $\eta^{-1}$ 放宽到 $\eta^{-(2-a)}$，代价是在两块都加场时要求 $\lambda_x$ 至多为 $\eta^{-a}$ 量级。原判据也由 (1) 推出，取 $a=1$ 即可。确实 $\pi_{x,0}$ 满足 FKG，乘递减密度 $\sigma_y/c(x,y)$ 后，递增量 $\lambda_x$ 的上尾只会减少。

## 全耦合的一份表由单层混合实场控制

令 $\mathbb Q$ 为双层 $e^W$ 律。对任意单层表事件 $E$ 有
$$
      \mathbb Q(r\in E)\le
        C\int_{\mathbb R^N} g(u)
        \pi_{|\Pi_Ju|^2,|\Pi_Iu|^2}(E)^{\theta}\,du,               \tag{2}
$$
其中 $\Pi_J,\Pi_I$ 为两个正交投影，$g$ 为固定可积函数，$\theta>0$ 固定。这里不要求事件单调，允许随窗改变。

先在第一层固定 $r$，只积分角度。对 $W^n$ 展开每个槽的位置及所属块。第一层给定两块振幅后，各自的角图为零场铁磁图，各块内的矩张量是非负权的 Kronecker 配对之和，见[振幅与链权 (6)](../../../os/vector/cluster.md#振幅单调差与正链权)。每个配对项与第二层收缩，就得到**指定每条边所属块**的点积乘积。按[点积 Wick](../../../dimer-hit/vector.md#任意阶点积比较)证明，第二层可换成同协方差高斯作上界。该证明先对指定块分配用两块反向单调性，再对每个块用至多两种实色，故逐项适用。于是对任意事件 $E$，
$$
     \mathbb E[e^W\mathbf1_E(r)]
      \le\mathbb E_0[e^{Q(K)/2}\mathbf1_E(r)],\qquad
     Q(A)=\sum_{ij} A_{ij}Y_i\cdot Y_j .
$$
高斯积分只换了没有读表的一层。若同时读两层任意事件，上述证明失去第二层的无条件 Wick 界。

写 $H=K-vv^{\mathsf T}$，对主项线性化，右边乘 $\eta^N$ 等于
$$
   (2\pi)^{-N/2}\int_{\mathbb R^N}
     e^{-\psi(|u|/\eta)}
     \mathbb E_{u/\eta}[\mathbf1_E(r)e^{Q(H)/2}]\,du,
   \qquad \psi(t)=t^2/2-\log\mathbb E_0 e^{t M^1}.
$$
[两种高斯积分](../../../dimer-hit/transverse.md#两种高斯积分)给某个固定 $p_*>1$ 下的界
$\mathbb E_{u/\eta} e^{p_*Q(H)/2}\le C e^{\psi(|u|/\eta)}$。具体取小 $\alpha>0$ 使 $K-\alpha vv^{\mathsf T}$ 逐项非负，$p_*(1-\alpha)<1$ 且 $p_*\ell_2^2<1$，再用该文 (10) 于减去主场平移的自旋，$H$ 消掉该平移。平方尾和次谱隙控制行列式。由 Hölder，取 $\theta=1-1/p_*$，则被积函数至多 $C e^{-\theta\psi(|u|/\eta)}\pi_{|\Pi_Ju|^2,|\Pi_Iu|^2}(E)^\theta$。因 $\eta T_*$ 有界且 $t\ge T_*$ 时 $\psi(t)\ge t^2/T_*^2$，指数项有固定可积上界。再用 $\eta^N\mathbb E e^W$ 的正下界即得 (2)。

## 把两层似然分开

仍用[投影块实验](../trace/posterior.md#投影块给出的罕见事件)的记号，
$$
      L_J(r,s)=\frac{\mathbb E[e^{W_J}\mid r,r'=s]}{\mathbb E e^{W_J}},
      \qquad
      A(r)=\int L_J(r,s)\,d\pi_0(s),\qquad
      B(r,s)=L_J(r,s)/A(r).
$$
$L_I$ 同理。$\mathbb Q_J$ 是按 $e^{W_J}$ 倾斜的双层律。其第一张表相对 $\pi_0$ 的密度为 $A$，给定第一张表以后，第二张表相对 $\pi_0$ 的密度为 $B$。

**第一因子。** $A$ 递增且 $\pi_0(A)=1$。利用 $\sigma_y$ 递减及零场 FKG，
$$
       \mathbb E_{\pi_{x,y}}[A/\lambda_x]
          =\mathbb E_{\pi_0}[A\sigma_y]/c(x,y)\le1/c(x,y).
$$
故 (1) 第二行给 $A/B_R$ 于几乎处处参数的 $\pi_{x,y}$ 下紧。在 (2) 中用事件 $A>LB_R$，先取窗长上极限再令 $L\to\infty$，积分可用反向 Fatou 再控制收敛。两块平方长度对 Lebesgue 零集的逆像为零测，故
$$
                     A(r)/B_R\quad\text{于 }\mathbb Q\text{ 下紧}.   \tag{3}
$$

**第二因子。** 对每个固定门槛 $h>0$，
$$
         \boxed{\quad
         \mathbb Q(B(r,r')>2h)\le2\mathbb Q_J(B(r,r')>h).
         \quad}                                                     \tag{4}
$$
$B(r,s)$ 随 $s$ 增，但这里没有断言它随 $r$ 增。

证明如下。$\mathbb Q_J$ 的两份表具有 FKG 格条件。事实上相对逐点 Beta 乘积的密度为一份有竖边的 $J$ 角图配分乘两份无竖边的 $I$ 角图配分再归一，混合对数导数非负，见[未耦合分量](../../../dimer-hit/projected.md#利用未耦合分量)。该格条件对 $k=1$ 也成立，此时 $N=3$ 且 $m=2$。因此给定 $r$ 后的律 $B(r,s)d\pi_0(s)$ 满足 FKG，并随 $r$ 随机递增。后一条也可直接用格条件得到 $r_1\le r_2$ 时 $B(r_2,s)/B(r_1,s)$ 随 $s$ 递增。将 $\mathbb Q_J$ 换成 $\mathbb Q$，两表密度另乘一个递减函数 $L_I$ 再归一。所以第一张表随机减小，固定第一张表以后的第二张也随机减小。

设
$$
       C_h(r)=\int(B(r,s)-h)_+\,d\pi_0(s)
            =\sup_E\left[\int_E B(r,s)\,d\pi_0(s)-h\pi_0(E)\right].
$$
最优集 $\{s:B(r,s)>h\}$ 递增。因第二张的条件律随第一张随机递增，故 $C_h$ 递增。对固定 $r$，$\mathbb Q$ 下 $B>2h$ 的条件概率至多为 $\mathbb Q_J$ 下的对应概率，后者至多 $2C_h(r)$。再对第一张表用随机序，得到
$\mathbb Q(B>2h)\le 2\mathbb E_{\mathbb Q_J} C_h\le 2\mathbb Q_J(B>h)$，即 (4)。

## 第一张表可以自适应选择第二张表的罕见集

对任意两表事件 $E_R$，记 $E_R(r)$ 为给定 $r$ 后关于第二张表的截面。若
$$
             \sup_r\pi_0(E_R(r))\le C\eta^2 B_R ,
$$
则 (1) 第一行推出 $\mathbb Q_J(E_R)\to0$。确实按[秩一辅助场积分与熵界](../trace/posterior.md#单层实验排除投影块的稀有振幅)，只需在 $e^{U_J}$ 律上证明，再去掉辅助积分中的差模式因子。积分权有固定可积控制。每个固定辅助场 $u\in\mathbb R^k$ 下，$x=|u|^2$，两张表是独立的 $\pi_{x,0}$。给定第一张，对任意 $a>0$，
$$
        \pi_{x,0}(E_R(r))
             \le Ca+\pi_{x,0}(\eta^2 B_R\lambda_x>a).
$$
由 (1) 对几乎处处的 $u$ 成立零上极限，先送窗长再送 $a\downarrow0$。故控制收敛给出结论。

取 $E_R=\{B>c/(\eta^2 B_R)\}$，$c>0$，因为 $B$ 的每一行积分为一，截面条件成立。由 (4) 得 $\eta^2 B_R B\to0$ 于 $\mathbb Q$ 概率，合并 (3)，
$$
                   \eta^2 L_J\longrightarrow0
                           \quad\text{于 }\mathbb Q\text{ 概率}.
$$
最后直接在全耦合律上截断。记 $c_*=\mathbb E_{\pi_0\otimes\pi_0} L_I L_J$，它有一致正下界。依[投影尾界 (4)](../trace/posterior.md#投影块给出的罕见事件)，
$$
 \mathbb Q\{\eta^2|W_I-U_I|>\delta\}
 \le \mathbb Q(\eta^2 L_J>b)
       +\frac{b}{c_*\eta^2}\mathbb Q_I\{\eta^2|W_I-U_I|>\delta\}
 \le \mathbb Q(\eta^2 L_J>b)+C_\delta b .
$$
令 $b\downarrow0$，对所有同维坐标块旋转求和，再用一致可积性，得所述压力结论。

**缺口。** 两条检验都只在单层正实场下进行。第二条中的似然仍按纯 $J$ 场计算，只把抽表的实际场改为混合场。尚不清楚加上任意固定正比例的互补场后，上尾能否小到允许 $a<1$，纯场下也未取得相应界。即使成立，仍须独立排除原单层四阶亏损趋零。
