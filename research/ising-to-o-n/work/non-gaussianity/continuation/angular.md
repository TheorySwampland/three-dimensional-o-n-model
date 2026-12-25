# 按双点角矩分组的二访估计

**研究推导，待复核。** 使用[两次角访问](../replica/visit.md)与[合用两种二访](../replica/chain.md)的有限图输入。下面的改进是按同一终点 $j$ 的双点角矩分组，控制组内每一对起点的角矩，再通过带一枚背景的交换保留普通二访中的一个比值。

对固定有限整数 $N\ge3$，取三维最近邻单位球面零场铁磁模型在[周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的周期极限态。记 $z_i=s_i^1+\mathrm i s_i^2$，$X_i=\sqrt2\,s_i^1$，
$$
  g_R=\langle z_0\bar z_{Re_1}\rangle,\qquad
  b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle .
$$
非负窗、归一化及半径条件同[两次角访问](../replica/visit.md)。即取非零非负光滑紧支函数 $\varphi$ 或一座固定实心盒的指标，$f_i=\varphi(i/R)/\|\sum_u\varphi(u/R)X_u\|_2$，$X_f=\sum_i f_i X_i$。对二进半径 $R$ 要求
$$
    b_l\le C_0 (R/l)^\rho b_R\quad(1\le l\le R),\qquad 1<\rho<3 .
$$
则
$$
 \boxed{\displaystyle
  1-\frac13\langle X_f^4\rangle
  \ \gtrsim_{N,\rho,C_0,\varphi}\quad
  \frac{b_R^2}{g_R}
    \left(\frac{R^3g_R^2}{\log^{5/2}(2R)}\right)^{5/21} .}          \tag{1}
$$
在 $b_R,g_R=R^{-1+o(1)}$ 的纪录上，幂由前文的 $-31/38$ 提高到 $-16/21$。这里不要求磁化率和自发磁化给出同一阈值。下界仍可趋零，未证明极限四点截断非零。

## 同组起点的双点矩上界

先取有限连通图，完全沿用[有限图的费用](../replica/visit.md#一张有限图上的费用)的假设。$D$ 有 $n$ 个点，$0<g\lesssim1$，非负窗满足 $\mathbb E X_f^2\lesssim1$，在 $D$ 上 $f_i\gtrsim h=1/(n\sqrt g)$。帽号代表给定平面外全部坐标后所得的圆周模型均值。以下各量按[合用两种二访](../replica/chain.md#固定全部平面外坐标)定义，
$$
 \begin{gathered}
 z_i=\lambda_i w_i,\quad |w_i|=1,\quad F=\sum_i f_i\lambda_i w_i,
 \quad V=\widehat{|F|^2},\quad m_i=\widehat{w_i\bar F},\\
 H_{ik}=\widehat{w_i^2\bar w_k\bar F},\quad
 Q'_{ik}=\widehat{w_i w_k\bar F^2},\quad I'_i=Q'_{ii},\\
 (a_{ik},k_{ik},d_{ik})=
   \big(\widehat{w_i\bar w_k},\widehat{w_i^2\bar w_k^2},
                        \widehat{w_i^3\bar w_k^3}\big),\\
 A_{ij}=f_j\lambda_j H_{ij}/I'_i,\quad
 p_{ij}=m_i a_{ij}/m_j,\quad t_{ij}=H_{ij}/m_j,\quad
 B_i=\sum_{k\in D}d_{ik},\quad \bar B=n^{-1}\sum_{i\in D}\mathbb E B_i .
 \end{gathered}
$$
只需看所有 $\lambda_i>0$ 的情形。$\sum_j A_{ij}=1$ 以全图为范围，$0<t_{ij}\le p_{ij}\le1$。本篇改用
$$
  L_{ij}^2=\frac{2VQ'_{ij}}{m_i^3m_j}\ \ge\ \frac{VI'_i}{m_i^4}\ \ge\ 1
$$
分组。两处不等式见[两种单访 (4)](../replica/visit.md#两种单访)。固定 $j\in D$，取任意非空 $E\subset D$，其中各点均满足
$$
   s\le m_i<2s,\quad L\le L_{ij}<2L,\quad
   p/2<p_{ij}\le p,\quad t/2<t_{ij}\le t,\qquad 0<t\le p\le1,\quad L\ge1 .
$$
则
$$
              Q'_{ik}\lesssim L^2s^4/V\qquad(i,k\in E).              \tag{2}
$$
确实，由[同号两腿矩阵](../traceaxis/active.md#一访的矩阵)（在该证明中固定的负源取 $\bar F$，即特化负源变量到相同相位乘非负系数，零系数取极限），$mm^{\mathsf T}-Q'/2\succeq0$，有实单位球内向量 $u_i$ 使
$$
  \frac{Q'_{ik}}{2m_i m_k}=1-(u_i,u_k)
    =\tfrac12\big(\|u_i-u_k\|^2+1-\|u_i\|^2+1-\|u_k\|^2\big).
$$
右端至多为经过 $j$ 的相应两项之和的两倍，而每项至多为 $4 L^2s^2/V$。故 (2) 成立，即使 $m_j$ 很小也不损失。

这还给出组内普通核的下界。置
$$
             \mathcal G=\{V>C_* L^2s^2\},
$$
其中 $C_*$ 是充分大的绝对常数。在 $\mathcal G$ 上，
$$
                     a_{ik}\gtrsim L^{-2}\qquad(i,k\in E).
$$
事实上由[双角 Gram 式 (2)](../elliptic/forecast/gram.md#两份角度)和普通四点配对上界，
$$
  s^4\le m_i^2m_k^2
        \le Q'_{ik}\widehat{w_i\bar w_k |F|^2}
        \lesssim (L^2s^4/V)(a_{ik}V+s^2).
$$
把右侧含 $s^2$ 的一项吸收即可。后面在 $\mathcal G$ 的补集上保留代价中的小因子 $V$。

## 保留普通二访中的比值

对任意支在 $E$ 上的概率表 $\mu$，以 $[\cdot]$ 表示自由起点指标 $i,k,l$ 独立按 $\mu$ 平均。记
$$
 A=[a_{ik}],\quad K=[k_{ik}],\quad B=[d_{ik}],\quad
 y_{ik}=H_{ik}/s,\quad W_{ik}=y_{ik}y_{ki}/a_{ik},\quad
 v_{ik}=k_{ik}/a_{ik},\quad \ell=\log(2/t).
$$
[合用两种二访 (2)、(5)](../replica/chain.md#在一份固定起点集合中计数)给
$$
 a_{ik}^9\le d_{ik},\quad A\gtrsim p,\quad K\gtrsim p^4,\quad
 B\gtrsim p^9,\quad A\le B^{1/9},\quad K\le B^{2/5}.
$$
在该文 (6) 推导中停在 $k_{ik}/a_{ik}\le\sqrt{k_{ik}}$ 之前，得到
$$
             t^2\lesssim K + p[v_{ik}]+p[W_{ik}]+t[y_{ik}].          \tag{3}
$$
具体地，普通桥的加权访问数二阶矩给出
$t^2\lesssim[\widehat{w_i^2\bar w_k^2 w_j\bar F}]/m_j$。
带背景六点式将被平均量除以 $m_j$ 后上控为常数乘
$$
  k_{ik}\left(1+\frac{a_{kj}m_i}{a_{ik}m_j}\right)
  +\frac{H_{ik}\widehat{w_k^2\bar w_i\bar w_j}}{a_{ik}m_j}.
$$
用 $a_{kj}m_i\lesssim p m_j$ 及该文 (3) 第二式，即得 (3)。

这里可对 $v_{ik}$ 用[带背景三角式 (1)](../../large-charge/labelexchange.md#三角不等式)。取背景 $+i$，四枚标签为 $+i,-x,-k,-k$，则三种乘积是
$$
 k_{ik}a_{ix},\qquad
 a_{ik}\widehat{w_i^2\bar w_k\bar w_x},\qquad
 a_{ik}\widehat{w_i^2\bar w_k\bar w_x}.
$$
平方并按 $f_x\lambda_x$ 求和得 $k_{ik}m_i\le4a_{ik}H_{ik}$。交换 $i,k$ 亦成立。另由 $y_{ik}\le 2a_{ik}$，得到
$$
       v_{ik}+W_{ik}\lesssim\min(y_{ik},y_{ki}).
$$
写 $J_{ik}=\widehat{w_i^3\bar w_k^3|F|^2}$。如[两个方向都强](../replica/chain.md#两个方向都强)，双角 Gram 式及磁矩上界给
$H_{ik}^2 H_{ki}^2\le Q'_{ik}J_{ik}$ 和 $[J_{ik}]\lesssim BV\ell$。故 (2) 给出
$$
    [v_{ik}+W_{ik}]^4\lesssim [y_{ik}^2 y_{ki}^2]
                     \lesssim L^2 B\ell .                            \tag{4}
$$

在 $\mathcal G$ 上还可用
$$
       K\lesssim L\sqrt B,\qquad
       [v_{ik}+W_{ik}]\lesssim L^3\sqrt{B\ell}.
$$
第一式用 $k_{ik}^2a_{ik}\le d_{ik}$ 和组内普通核下界。第二式用 $[v_{ik}]\lesssim L^2 K$、$[W_{ik}]\lesssim L^2[y_{ik}y_{ki}]$ 以及 (4) 的中间量。

## 计数

令
$$
 \begin{aligned}
 M_0&=\min(p^{-9},t^{-5}),\\
 M_1&=\min(p^{-9},L^2\ell p^4t^{-8}),\\
 M_2&=\min(p^{-9},L^{30/13}\ell^{45/26}t^{-60/13}).
 \end{aligned}
$$
将证
$$
                \sum_{i\in E}1/B_i\lesssim M_0+M_1+M_2.              \tag{5}
$$
先证同样的上界控制 $1/B$。设 (3) 的常数为 $C$。若前三项之和至少是 $t^2/(64C)$，用 $K\le B^{2/5}$、(4) 及 $B\gtrsim p^9$，即得 $1/B\lesssim M_0+M_1$。

在 $\mathcal G$ 上上述两种情况由刚才的另外两式分别得到
$$
 \widetilde M_0=\min(M_0,L^2 t^{-4}),\qquad
 \widetilde M_1=\min(M_1,L^6\ell p^2t^{-4})
$$
作为上界，因而 (5) 中可同时将 $M_0,M_1$ 换为这两项。

若 (3) 的前三项之和低于前述门槛，则限制并重新归一化到任一 $\mu$ 质量至少 $1/4$ 的子集，前三项之和至多放大十六倍。于是每个这样的子集上 $[y_{ik}]\ge ct$，其中 $c>0$ 为固定常数。原表中，出向均值 $\sum_l\mu_l y_{kl}<ct/8$ 的 $k$ 质量小于 $1/4$，否则在该子集内部的均值小于 $ct/2$。入向均值同理。从而
$$
                         [H_{ik}H_{kl}]\gtrsim s^2 t^2 .
$$
用[只知道一个方向强](../replica/chain.md#只知道一个方向强)中的双角 Gram 式、同点两腿抽取和 Hölder 估计，
$$
 \begin{aligned}
 P_{ikl}&=\widehat{w_i^2w_k\bar w_l\bar F^2}
                     \lesssim I'_i a_{kl}+H_{il}Q'_{ik},\\
 R_{ikl}&=\widehat{w_i^2\bar w_k^3w_l |F|^2},\qquad
 [R_{ikl}]\lesssim\sqrt{BKA}\,V\ell^{3/2},\\
 H_{ik}^2H_{kl}^2&\le P_{ikl}R_{ikl}.
 \end{aligned}
$$
由 (2) 及 $H_{il}\le2s a_{il}$，直接有 $[P_{ikl}]\lesssim L^2s^4 A/V$。故 Cauchy 给
$$
 t^4\lesssim s^{-4}[P_{ikl}][R_{ikl}]
    \lesssim L^2\ell^{3/2} A^{3/2}\sqrt{BK}
    \le L^2\ell^{3/2} B^{13/15}.
$$
这给 $1/B\lesssim M_2$。最后取 $\mu_i=(1/B_i)/\sum_{k\in E}(1/B_k)$，则
$B\le\sum_{i\in E}\mu_i^2 B_i=(\sum_{i\in E}1/B_i)^{-1}$，证毕。

## 代价求和

按[两种单访](../replica/visit.md#两种单访)记 $T_{ij}=U_{ij}^2/Q_{ij}$，则
$$
 T_{ij}=\frac{\lambda_i^3\lambda_j H_{ij}^2}{2Q'_{ij}}
 \le\min\left(\frac{\lambda_i^3 m_i}{f_j}A_{ij}t_{ij},
              \frac{Va_{ij}t_{ij}^2}{m_i^2p_{ij}L_{ij}^2}\right).
$$
第一项用 $Q'_{ij}\ge I'_i m_j/(2m_i)$，第二项直接代入 $L_{ij}$。
取 $s=x\sqrt g$，在 $D^2$ 按 $x,t,p,L$ 四个二进参数分组，组内对每个 $j$ 记起点集为 $E_j$。以 $S(x,t,p,L)$ 表示该组 $T_{ij}$ 之和的期望除以 $n^2g$，令 $\Gamma=(\bar B/(ng^2))^{1/2}$。由 (5) 和 $\sum_{i,j\in D} a_{ij}^9/B_i\le n$，
$$
   \sum_{j\in D}\sum_{i\in E_j} a_{ij}/B_i
              \lesssim n(M_0+M_1+M_2)^{8/9}.
$$
和[合用两种二访的分组求和](../replica/chain.md#分组求和)一样，对两项取几何平均，第一项乘 $B_i$，第二项除以 $B_i$，用 Cauchy 及行和一，得
$$
 \begin{aligned}
 S(x,t,p,L)&\lesssim \Gamma x^{-1/2} t^{3/2}p^{-1/2}L^{-1}
                         \sum_{q=0}^2 M_q^{4/9},\\
 \sum_{p,L} S(x,t,p,L)&\lesssim t\min(x,1).
 \end{aligned}
$$
第二行只用第一项、$\sum_{i\in D}\lambda_i m_i\lesssim V/h$ 和 $\mathbb E V\lesssim1$。

第一行若只计 $\mathcal G$，可用 $\widetilde M_0,\widetilde M_1$。只计补集时，第一行整个右边可额外乘上 $\min(1,x\sqrt g L)$，因为 Cauchy 的第二因子含 $\sqrt{\mathbb E[V\mathbf1_{\mathcal G^c}]}\lesssim\min(1,x\sqrt g L)$。

分别对 $t^{3/2}p^{-1/2}L^{-1} M_q^{4/9}$ 在 $p\ge t,L\ge1$ 求和。

* 对 $M_2$，关于 $L$ 的两条幂斜率是 $-1,1/39$，在 $L=p^{-39/10}\ell^{-3/4}t^2$ 两侧求和得 $O(t^{-1/2}p^{-3/5}\ell^{3/4})$，再求和得 $O(t^{-11/10}\ell^{3/4})$。
* 在 $\mathcal G$ 上，用 $\widetilde M_0\le L^2 t^{-4}$ 得 $O(t^{-7/9})$。对 $\widetilde M_1$ 先固定 $L$，可放大到所有二进 $p$。将 $p^{-9}$ 分别与 $L^2\ell p^4 t^{-8}$ 和 $L^6\ell p^2 t^{-4}$ 取较小者，在各自交点两侧求和得
$$
    O\left(\min\big(
         t^{-33/26}\ell^{9/26} L^{-4/13},\
         t^{-3/22}\ell^{9/22} L^{16/11}
                    \big)\right).
$$
再对 $L$ 求和，得 $O(t^{-15/14}\ell^{5/14})$，可用 $M_2$ 项的上界控制。
* 在补集上，$M_0\le t^{-5}$ 给 $p$ 求和后 $O(t^{-11/9} L^{-1})$，$M_1$ 给上行最小值中的第一项。两者乘上 $\min(1,x\sqrt g L)$ 后对 $L$ 求和，合计至多 $C t^{-33/26}\ell^{9/26}(x\sqrt g)^{4/13}$。

因此
$$
  \sum_{p,L} S(x,t,p,L)\lesssim
       \min\left(t\min(x,1),\
             \Gamma x^{-1/2}t^{-11/10}\ell^{3/4}
         +\Gamma g^{2/13} x^{-5/26}t^{-33/26}\ell^{9/26}\right).
$$
在三维应用中，$n\asymp R^3$，$g=g_R\lesssim R^{-1}$。对 $t<R^{-2}$ 不分 $x$ 直接按行和求和，总计 $O(R^{-2})$。其余各项取 $\ell\lesssim\log(2R)$，后两项分别和第一项取小，对 $t$ 在交点两侧求和得
$$
  O\left((\Gamma\log^{3/4}(2R))^{10/21}
                   x^{-5/21}\min(x,1)^{11/21}
   +(\Gamma g^{2/13}\log^{9/26}(2R))^{26/59}
                   x^{-5/59}\min(x,1)^{33/59}\right).
$$
两项关于 $x$ 都可和。又 $\bar B\ge1$，故 $\Gamma\gtrsim\sqrt g$ 且 $\Gamma\gtrsim R^{-1/2}$。若 $\Gamma\le1$，则 $(\Gamma g^{2/13})^{26/59}\lesssim\Gamma^{34/59}\le\Gamma^{10/21}$，若 $\Gamma>1$ 直接用 $g\lesssim1$ 即可。由[三荷与三维](../replica/visit.md#三荷与三维)对充分大偶周期图有 $\bar B\lesssim\log(2R)$。所以
$$
 \frac{\mathbb E\sum_{i,j\in D}T_{ij}}{n^2g_R}
      \lesssim\left(\frac{\log^{5/2}(2R)}{n g_R^2}\right)^{5/21}.
$$
在同一节的内盒上有 $\mathbb E I_i\gtrsim b_R$，其中 $I_i=\lambda_i^2 I'_i/2$。将此与上式代入[横色旋转的费用不等式 (2)](../replica/visit.md#一张有限图上的费用)，对每个固定 $R$ 取周期极限即得 (1)。
