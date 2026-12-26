# 真面终点相对独立面积的密度尾

**研究推导，待复核。** 延用[首达报告和真实终点](prefix.md#单层终窗撤销标记)的三维偶周期磁化率端点、W、$N\ge3$、$3/2<\rho<2$、非零光滑面窗 $h\ge0$ 与起端紧集 $D_-$。若用可积二荷纪录，仍可取其实际指数 $1<\rho<3/2$ 作下文的核上界；[薄窗极限](../replica/roughend.md#结论)只须另取稍大的宽指数小于二。先热力学再格距极限。

令 $\sigma_R$ 为面窗的格点概率，$\sigma_R(j)=h(j/R)/\sum_k h(k/R)$，求和只在该面上。令 $\mathcal B$ 为 $w\to h$ 真实桥概率。报告 $\omega$ 为读至首达镜面的入步真前缀，含起点与全部已读时间，未读入步后的停留。若实际终点为 $j$，定义
$$
         p_\omega(j)=\frac{\mathcal B(j\mid\omega)}{\sigma_R(j)}
           =\frac{V_q(y,j)}
                  {\sum_k \sigma_R(k)V_q(y,k)}
$$
只在正权处取值。$y$ 是实际活动格点，$q$ 是**刚停下的**余表，含端腿实际半径。则
$$
  \boxed{\quad
     \limsup_R\sup_w
          \mathcal B\{p_\omega(j)>M\}
         \le C M^{-a},\qquad
               a=\frac{2-\rho}{2(1+\rho)},\quad M\ge1 .
  \quad}                                                            \tag{1}
$$
起端可为任意非负非零权，包含一枚格点，只需支在 $D_-$。特别，任何报告可测的格点集合 $E_\omega$，若 $\sigma_R(E_\omega)\to0$ 于真实前缀概率，则 $\mathcal B(j\in E_\omega)\to0$。这里没有以实际末图边缘作附加假设。下面先处理逐份报告有 $\sigma_R(E_\omega)\le u$ 的情形。

## 同时把真实起端平移成一层

原测度及带事件质量都对起端线性，故可取任一格点 $i/R\in D_-$，权为 $1/\sqrt{g_R}$。真实桥质量有统一正上下界。固定 $\ell,\epsilon\in(0,1)$，按[正开侧薄钟](prefix.md#单层终窗撤销标记)在真面前方高度 $[\epsilon,2\epsilon]$ 取速率 $\tilde v^\epsilon$。下节给出
$$
 \begin{aligned}
 \limsup_R K_\theta(\tilde v^\epsilon)&\le C\epsilon^{2-2\rho},\\
 \limsup_R\sup_i \mathcal B\{L_{\tilde v^\epsilon}\le\ell\}
              &\le C\big(\ell+\epsilon^{2-\rho}/\ell^2\big).
 \end{aligned}                                                      \tag{2}
$$

对单点起端直接作反射平方会遇到两枚点腿，无法同时放进方差有界的正包络窗。先对一访积分作如下处理。对负侧任意起端 $u_0$ 和非负的报告与终点测试 $H$，令 $A_H(u_0)$ 表[反射构造](prefix.md#有限图的标记比较)中的双腿函数。取 $H=\mathbf1_{\{j\in E_\omega\}}$，令 $i+t$ 是 $i$ 沿面平移后的起端。把原桥、测试和终点权平移同一个 $t$，$|t|\le R$，对 $t$ 取光滑概率平均。不同 $t$ 在报告中由实际起点唯一给出。得到一份新的双腿函数 $A$，其活动腿的起窗为光滑平面概率窗 $w'$ 除以 $\sqrt{g_R}$，第二根腿的权可能随报告变动，写成 $a_\omega(j)$。逐份有
$$
   0\le a_\omega(j)\le h_{+,[R]}(j),\qquad
           \sum_j a_\omega(j)\le C u/\sqrt{g_R},
$$
其中固定 $h_+$ 支配 $h$ 的全部这些平移。把钟也换成一枚支配全部平移的固定钟，记为 $v_*^\epsilon$，所需的第一行 (2) 不变。由非负桥积分及平移不变性，**原来的一访事件质量**至多 $\langle A Q_{v_*^\epsilon}\rangle$。这是先平移再作反射平方，未把两个同移的点端拆成独立平移。

记 $q_*$ 为整条跨面桥的末表。在 $\langle A\,\theta A\rangle$ 中只保留左边的选点，右边的第二根腿用 $h_{+,[R]}$ 放大，得到上界
$$
   \int d\mu_{w',\theta w'}(\gamma)
          \sum_j a_{\omega_L}(j)V_{q_*}(j,h_{+,[R]})\le C u+o(1).
                                                                    \tag{3}
$$
确实由[整行总变差 (1)](margin.md#一条旧桥及终点逐项取模)可用 $V_0(j,h_{+,[R]})$ 替换，误差在取上界 $a_\omega(j)\le h_{+,[R]}(j)$ 后仍消失。起窗、镜像窗与 $h_{+,[R]}$ 之和是共同包络，其方差有正上下界，归一四阶亏损趋零，见[各磁端皆为薄窗](../replica/roughend.md#无时间标记的输入)。此处任意起点列可先抽取位置收敛子列。又由磁核行和及 $\rho<2$，$V_0(j,h_{+,[R]})\le C\sqrt{g_R}$，即得 (3)。

于是反射 Cauchy 及 (2) 给
$$
 \limsup_R\sup_{w,E}\mathcal B(j\in E_\omega)
    \le C\left(\ell+\epsilon^{2-\rho}/\ell^2+
                    \ell^{-1}\epsilon^{1-\rho}\sqrt u\right),
$$
上确界仅取逐份 $\sigma_R(E_\omega)\le u$ 的测试。令 $\epsilon=\ell^{3/(2-\rho)}$，$\ell=u^a$，三项同阶。对 $\{p_\omega>M\}$ 每份面积至多 $1/M$，证明 (1)。若仅依概率趋零，先丢弃 $\sigma_R(E_\omega)>u$ 的报告，再送 $u\downarrow0$。

## 薄钟费用

取 $p=G*h_+$ 为真面势，$k=h_+/p$。用一枚光滑法向概率核将 $k$ 平移到高度 $[\epsilon,2\epsilon]$ 并作平均。所得正侧钟的速率 $v^\epsilon$ 以 $R^{-3}/b_R$ 为单位，面钟 $v^0$ 用 $R^{-2}/b_R$。上节的 $\tilde v^\epsilon,v_*^\epsilon$ 只须依次增大其切向母窗，以光滑紧支非负窗覆盖全部单位平移，法向核不变。两份反射钟的定标间距至少 $2\epsilon$，沿用二荷纪录和轴向比较后，其反射范数平方至多
$$
         C\int_{|z|\le C,\ z\in\mathbb R^2}
                    (\epsilon+|z|)^{-2\rho}\,dz
                                      \le C'\epsilon^{2-2\rho}.
$$
分量系数只改变常数。此处先固定 $\epsilon$，未用同侧的普通二阶矩。

对第二行 (2)，按[单层终窗的撤标记](prefix.md#单层终窗撤销标记)，先平移平均，把两端换作 $w'$ 和 $h_+$，将钟缩至 $v^\epsilon$ 即可。面钟 $L_{v^0}/\alpha$ 的极限为均值一的指数律，故短于 $2\ell$ 的质量上极限为 $O(\ell)$。另外
$$
     \limsup_R\int |L_{v^0}-L_{v^\epsilon}|^2\,d\mu_{w',h_{+,[R]}}
                         \le C\epsilon^{2-\rho}.                    \tag{4}
$$
按[薄窗极限 (2)](../replica/roughend.md#结论)，左边在每个位置收敛的子列上是
$$
  2\alpha^2\int (Gw')(x)G(x-y)(Gh_+)(y)\,d\Delta(x)\,d\Delta(y),
$$
$w'$ 在此表示起面密度极限，$\Delta$ 是 $k$ 的真面测度与平移平均测度的差。由正 Yukawa 混合及 $G(z)\le C|z|^{-\rho}$，在有界区域的非零点有 $|\nabla G(z)|\le C' |z|^{-\rho-1}$，逐项以半径减半的核支配即可。对切向距离 $\le 4\epsilon$ 的中边用 $G$ 的面行和，积分代价为 $O(\epsilon^{2-\rho})$。其余处用一枚 $\Delta$ 的法向差，费用至多
$$
        C\epsilon\int_{4\epsilon}^{C} r^{-\rho}\,dr
                              \lesssim\epsilon^{2-\rho}.
$$
可始终在靠起端的 $x$ 上取差，$Gw'$ 光滑有界且导数有界，$Gh_+$ 一致有界。这给出 (4)，Chebyshev 即证 (2)。

(1) 比较的是终点相对独立面积的上尾。终点小窗可以随格点报告选择，尚未据此取得以真实首达点为中心的势核级**下界**。对远于本尺度任意多倍的起端，平移后磁窗方差与目标质量的比例还需另估。
