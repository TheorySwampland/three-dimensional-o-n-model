# 零场上两枚远点在较早时刻的必要下界

**研究推导，待复核。** 以下是[双本远对](twinratio.md)去掉开关先验的版本。与[第一次零场下界](twintail.md)相比，横向距离下限的幂可任取接近零；与[开关实验](twincap.md)相比，真实和的正密度又具有平移不变性。本页假设 W 以及二荷余核为零，未排除这一下界。

## 结论

三维最近邻 $N=3,4$，取偶周期磁化率端点的同温度周期热力学极限。假设 W 且在[后方分色](twinpast.md)的 $1+\eta$ 二荷纪录有 $K_0=0$，$0<\eta\le1/100$。写 $n=R^3,\ b=b_R,\ g=g_R,\ Y=n b^2$。取两份独立零场样本，$U=(q+q')/\sqrt2, V=(q-q')/\sqrt2$。对 $u=(u_1,u')$，置
$$
      Q^*_{0u}=\frac{(|u'|_\infty/R)^{2\rho}}{b^2}
                              \mathbb E[V_0 V_u\mid U],
                 \qquad \rho=1+\eta .
$$
$U$ 可用整个格上的和。对每份充分慢的 $\tau\downarrow0$，都有
$$
     t=l/R\lesssim_\eta \tau^{1/(6\eta)},\quad l\ge1\text{ 二进},
             \qquad t^{8\eta}/2\le r\le C
$$
使
$$
  \boxed{\quad
   \frac1{(Rt)(Rr)^2}\!
     \sum_{\substack{Rt\le 1\vee u_1<2Rt,\ u_1\ge0\\
                         Rr\le |u'|_\infty<2Rr}}
          \mathbb E\left[Q^*_{0u}\,
                  \mathbf1_{Q^*_{0u}>c_\eta t^{-1+26\eta}}\right]
                    \gtrsim_\eta \tau^{-1}t^{6\eta}.
      \quad}                                                        \tag{1}
$$
这里 $r$ 也可取二进。特别 $Rr\gtrsim R^{1-8\eta}$，所有位移中 $u_1/|u'|\to0$。若在这些位移的平均中有一致的 $1+\epsilon$ 次矩上界，$(1-26\eta)\epsilon\ge 6\eta$，则矛盾。

在[前方时钟](twinforward.md#接口和交叉费用)的实际记录上，用[第一枚点时段的平均](twinfar.md#第一枚点的时段)
$\mathcal A_{t,r}$，$i$ 为前方点，$j$ 为当前面活跃点，$Q_{ij}(s)=x_{ij}^{2\rho}R_{ij}(s)/b^2$。$H_{ij}(s)$ 用[同一记录的普通二点](twinratio.md#同时出现的量)定义。则上述同一对 $t,r$ 上有
$$
  \boxed{\begin{aligned}
       &E=\{2c_\eta t^{-1+26\eta}<Q_{ij}(s)\le t^{-1-12\eta},
                                          \quad H_{ij}(s)\le t^{-12\eta}\},\\
       &\mathcal A_{t,r}(Q_{ij}\mathbf1_E)
                     \gtrsim_\eta\tau^{-1}t^{6\eta},\qquad
          \mathcal A_{t,r}(\mathbf1_E)
                     \gtrsim_\eta\tau^{-1}t^{1+18\eta},\\
       &R_{ij}(s)\ge 2c_\eta(b/g)^2 t^{-1+38\eta}
                 \sum_{Z=X,Y_{\rm spin}}|\widehat{Z_i Z_j}_s|^2
                                       \qquad\text{在 } E .
  \end{aligned}}                                                     \tag{2}
$$
这里 $R_{ij}$ 是对差二点，不是读和后的和协方差。最后一式的右端用第一份样本的任意两根固定实色。

## 从两个线性读数恢复能量

取[后方实验 (1)](twinpast.md#结论)和[前方实验 (1)](twinforward.md#接口和交叉费用)，$T=P,Q$ 表后方两个线性读数。给定纪录子列，可先选后方参数及读数的逼近对角列，再要求 $\tau_0\le\tau,\ D_0/\tau\to0$。这说明了充分慢的含义。对前方每个 $i,T$，记总能量 $L_i^T$ 和局部绝对和 $J_{i,t}(z)$ 如[一次绝对和](twinfar.md#一次绝对和)。由前方初值，$\sum_{i,T}L_i^T\gtrsim Y$。仍有
$$
         J_{i,t}(z)\lesssim_\eta Y t^{1-2\eta}z
                     + n b\, t^{1-\eta} z\sqrt{\tau t^\gamma L_i^T}.
                                                                    \tag{3}
$$
确实在原证明的段末 $d$，以两份实际输入在截至段末所有已读位置的无序对，连同**后方记录** $\mathcal Y_0$ 为条件，定义 $Z=\mathbb E[T^-V_i\mid\mathcal U_d,\mathcal Y_0]$。无序对中要包括后方窗的每个位置。给定这些值以后，两段的报告都只用和，后方选集也已知。排序的正关联给 $Z\ge0$，$\mathbb E Z=\mathbb E a_i^T(0)\lesssim b$。用后方读数的固定阶矩和末面真实过去预测，得 $\|Z\|_k\lesssim_k b t^{-\rho}$。余下的凸比较和行和计算完全是同一份原图，给出 (3)。

[两份截断 (2)](twinforward.md#两份截断)的第一行和 (3) 给出[去掉近点和小响应 (2)](twinfar.md#去掉近点和小响应)。普通二点仍有[固定阶矩 (2)](twinratio.md#普通二点的固定阶)。这里初值是给定后方报告后的条件期望，只要将条件扩大到空带中间的真实过去即得所需各阶界。此后分段投影和时钟均保持。按[上端例外](twinratio.md#删去上端的例外)，可去掉 $Q_{ij}>t^{-1-12\eta}$ 或 $H_{ij}>t^{-12\eta}$ 的能量。再去掉 $|K^T_{ij}|>2 C_\eta t^{-\eta}R_{ij}$ 的能量，按第二份截断总费用至多 $C_\eta\tau Y$。

在剩下的项上有 $x_{ij}>t^{8\eta}$，
$$
    R_{ij}\gtrsim_\eta b^2 t^{-1+9\eta},\qquad
        Q_{ij}>2c_\eta t^{-1+26\eta}.
$$
以第一份截断再作一次计费，$|K^T_{ij}|$ 的另一份换成 $2C_\eta t^{-\eta}R_{ij}$，得到
$$
    1\lesssim_\eta \tau\sum_t t^{-5\eta}
         \sum_{t^{8\eta}/2\le r\le C}r^{-2\eta}\,
                    \mathcal A_{t,r}(Q_{ij}\mathbf1_E).
$$
内和的权至多合计 $C_\eta t^{-16\eta^2}$，而 $6\eta-5\eta-16\eta^2>0$。由此选一对 $t,r$ 得 (2) 的质量下界，另两项按事件定义即可。$\mathbb E Q_{ij}\lesssim1$ 给所列的 $t$ 上限。

## 从原图直接检验

对任意确定时刻 $s$，$Q_{ij}(s)$ 是全格真实和上的 $Q^*_{ij}$ 的条件均值。还可只在两盒 $I_0\cup I$ 上读精度 $2\tau/Y$ 的确定高斯报告，记 $Q^H$ 为 $Q^*$ 关于这份报告的条件均值。按[确定报告的嵌入](twintail.md#证明)，两段可一起模拟，因为支持不交，后方截停时刻可先独立选出。给每点预取相应确定精度的标准布朗流，后方时段线性换时为单位长度。故
$$
       \min_{J=*,H}
          \mathcal A_{t,r}
          \left(Q^J_{ij}\mathbf1_{Q^J_{ij}>c_\eta t^{-1+26\eta}}\right)
                              \gtrsim_\eta\tau^{-1}t^{6\eta}.
                                                                    \tag{4}
$$
两份样本又都是零场，$Q^*$ 可平移，对每个给定位移 $u=i-j$ 至多 $C n$ 个起点，每个时段长一，故 (4) 给 (1)。

也可在两盒读[至多三枚稀疏分块标签](twinbit.md)，对 $0<\epsilon\le1/4$，在同一对 $t,r$ 有
$$
          \mathcal A_{t,r}((Q^{\mathcal L}_{ij})^{1+\epsilon})
                      \gtrsim_{\eta,\epsilon}\tau^{-1}
                       t^{6\eta-(1-26\eta)\epsilon}-o(1).
$$
这些确定报告的检验没有要求 (2) 最后一行在换报告后仍保持。
