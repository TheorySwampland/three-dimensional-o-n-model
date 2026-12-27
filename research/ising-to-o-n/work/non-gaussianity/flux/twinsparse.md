# 稀疏读签的极远点对与双空孔

**研究推导，待复核。** 取[稀疏双本实验](twinthin.md)，三维最近邻 $N=3,4$，原温度偶周期热力学极限，W、$K_0=0$ 和 $1+\eta$ 二荷纪录，$0<\eta\le1/100$。与[至多三枚标签](twinplain.md#从原图直接检验)相比，这里任一格点至多一枚，全部实际读点都有显式的分离距离。此外只在当时已读的那一侧保留简单位。

## 必须检出的异常量

在后方盒和前方盒上按[候选币](twinthin.md#位置及逐点筛选)给出 $S_*$，不同点距离至少
$$
                     m=\lfloor c_* (Y/\tau)^{1/3}\rfloor .
$$
取前方盒中的 $i,j$，$i_1\ge j_1$。$j$ 为较早面的点，$x_{ij}=|i'-j'|_\infty/R$。对档 $t=l/R$，令 $\mathcal O_{ij}$ 只含 $S_*$ 及如下位置的符号：

* 在顺序中严格先于 $j$ 的所选位置。
* 从中再去掉距 $i$ 或 $j$ 至多 $c_\eta m\log^{1/3}(1/t)$ 的点。

取两份独立零场样本，令
$$
      Q^{\mathcal O}_{ij}=\frac{x_{ij}^{2\rho}}{b^2}
                      \mathbb E[V_i V_j\mid\mathcal O_{ij}],\qquad
      \mathcal A_{t,r}(F)=\frac1{n^2 t r^2}
            \sum_{\substack{i,j\in I,\ j\in D_{i,t}\\r\le x_{ij}<2r}}
                                      \mathbb E F_{ij} .
$$
$D_{i,t}$ 指 $i_1\ge j_1$ 且 $l\le 1\vee(i_1-j_1)<2l$，同面允许两种顺序。则有
$$
    \boxed{\begin{gathered}
        t\lesssim_{\theta,\eta}\tau^{1/(6\eta)},\qquad
                   t^{8\eta}/2\le r\le C,\\
       \mathcal A_{t,r}\big(Q^{\mathcal O}_{ij}
                       \mathbf1_{Q^{\mathcal O}_{ij}>t^{-1+27\eta}}\big)
                              \gtrsim_{\theta,\eta}\tau^{-1} t^{6\eta}.
     \end{gathered}}                                                 \tag{1}
$$
$Rr$ 至少为 $cR^{1-8\eta}$。$c_\eta>0$ 充分小；$\tau\downarrow0$ 取得充分慢。允许改成给出所有点的符号再挖孔，或不挖孔。也可按所取档选定**一张确定的分离位置表**使符号和点对平均有同样下界。尚未得到在这份稀疏支持上的相反界。

## 离散时钟上的平方积分

对前方任一确定二进块内的连续子段，取 $u=\tau (|B|/R)^\gamma$，$|B|$ 计面数。对该段开始时选定的任意原读数 $L$，在每一步前置
$$
        A_j=d_j\operatorname{Cov}_{<j}(L,U_j)^2 .
$$
由[逐点过滤的伴随界](../reconnect/bit.md#逐点过滤)，有
$\mathbb E_{<j}\sum_{k\succeq j}A_k\le C_\theta u\,\widehat{L^2}_{<j}$
（只在该子段）。确实同一份对偶证明把行和截在整个块上，时钟 (1) 给 $d_j\sum_{k\in B}R_{jk}\le C_\theta u$。于是对固定 $p\ge2$，
$$
             \left\|\sqrt{\sum A_j}\right\|_p
                          \lesssim_{p,\theta}\sqrt u\,\|L\|_p .        \tag{2}
$$
$p=2$ 直接。对 $p>2$，令 $a=p/2$，$C_j=\sum_{k\preceq j}A_k$。取末格为 $d$，按前缀增长量先写
$$
      C_d^a=\sum_j(C_j^{a-1}-C_{j-1}^{a-1})\sum_{k\succeq j} A_k
$$
（首项的前一值取零）。$C_j$ 已在 $j$ 步前确定，故取期望后右端至多
$C_\theta u\,\mathbb E[C_d^{a-1}\sup_j\widehat{L^2}_{<j}]$。按 Hölder 和 Doob 即得 (2)。这是可预测二次变差的矩，未用它代替全部跳跃的高阶矩。

## 方向及两次截断

将[前方实验的两次截断 (2)](twinforward.md#两份截断)中的积分改成逐格求和，$\lambda_j$ 改成 $d_j$。结论不变。确实只在用单点预测误差和可分的截断余项时涉及时间变化。单点误差用 (2) 的二阶，可分余项用四阶，固定读数的后验均值用普通 Doob。无序对和、光滑截断及两份真实过去的预测都不变。

在[一次绝对和 (1)](twinfar.md#一次绝对和)中，近点用 $x_{ij}\le z$，逐格累加带号的 $U_j$，不论是否开放，在本步揭晓候选币前就加上新系数。由[离散协方差漂移](twincell.md#只用一次行和付漂移)，本步的漂移乘 $d_j$，第二因子的平方费用仍用块行和。第一因子用 $L_i^T$。终点非负密度和矩按[前方段末的投影](twinplain.md#从两个线性读数恢复能量)。故以全部列求和的 $J_{i,t}(z)$ 有原上界。对能量逐步用 $d_j a_j^T\lesssim\tau b/Y$ 和 $d_j\lesssim \tau/Y$，遂得到[去掉近点和小响应 (2)](twinfar.md#去掉近点和小响应)。给第二次截断的余项支付 $O(\tau Y)$ 后，按[零场远对](twinplain.md#从两个线性读数恢复能量)相同的档求和，于某对 $t,r$ 得
$$
     \mathcal A_{t,r}(Q_{ij}^{<j}
           \mathbf1_{Q_{ij}^{<j}>c' t^{-1+26\eta}})
                           \gtrsim_{\theta,\eta}\tau^{-1} t^{6\eta}.
$$
这里 $Q_{ij}^{<j}$ 只用筛选实验中该格的步前历史。没有附加普通二点的限制，故不需要在带跳时钟上估计两枚磁腿的时间极大值。

最后给出 $S_*$ 和其中先于 $j$ 的全部符号。再补的候选币和筛选种子在已知位置表后可独立于信号和符号抽取。因而上式可用[正密度的条件 Jensen](twintail.md#证明)转给这些位，门槛只减半。以此为起点，按[挖孔](twincell.md#挖孔)删除两端附近至多 $C(1+c_\eta^3\log(1/t))$ 枚符号，条件均值之比至多为三的相应次幂。取 $c_\eta$ 充分小，得 (1)。最后按位置表求平均即可得到确定表的陈述。
