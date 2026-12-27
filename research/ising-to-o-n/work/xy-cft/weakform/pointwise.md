# 固定高度的逐频形状律

**研究推导，待复核。** 取[整份光面测度的运输界](sample.md)的 W。用 $u(z)$ 表[磁一次的解析嵌入](../atlas/causal.md)，$\eta(d\sigma,d\lambda)$ 表[标准整锥的形状和偏移](../atlas/spectrum.md#两个切面的归一)。本页假设
$$
                              \eta(1)=1 .                           \tag{1}
$$
这只要求标准部分占满磁一次。记 $\eta_\sigma$ 为其形状边际。对 $\zeta\in\mathcal V$ 且 $\|\zeta\|\le1$，以 $\mathfrak s(\zeta)$ 表标准化光面形状 $\sigma$ 在 $\zeta$ 上的谱律，将不足一的质量放在 $\delta_0$。两份形状律之间仍用[二层二次运输距离](sample.md#结论) $\mathcal W$，内层按标准化实轴形状的 $W_2$。

## 结论

对任一固定 $y>0$，
$$
                     \boxed{\quad
          \mathcal W\big(\mathfrak s(u(t+iy)),\eta_\sigma\big)
                                      \longrightarrow0
                              \qquad(|t|\to\infty).
                    \quad}                                         \tag{2}
$$
实边上对任一 $w=w(T)\to\infty,\ w/T\to0$，
$$
   \mathcal W\left(\frac1{2w}
             \int_{T-w}^{T+w}\mathfrak s(u(-t))dt,\eta_\sigma\right)
                                  \longrightarrow0 .                \tag{3}
$$
负侧换成正侧仍成立。这里不要求偏移有一阶矩。特别真实频率的分辨率可比[固定比值频窗](channel.md)细得多。

若另有 $\int |\lambda|^\beta d\eta<\infty$，$0<\beta\le1$，则 (2) 中的距离平方为 $O_y(|t|^{-2\beta/5})$。还可在一枚固定高度向量上读取向无穷移动的远窗。对 $h\in C_c(\mathbb R\setminus\{0\})$，$X\to\infty,\ X=o(|t|^{2\beta/3})$，有
$$
       \boxed{\quad
  X^3\left\langle u(t+iy),\int h(z/X)d\sigma(z)\,u(t+iy)\right\rangle
                           \ \longrightarrow\,
                         \frac2\pi\int h(z)|z|^{-4}dz .
        \quad}                                                      \tag{4}
$$
没有从 W 得到 (1) 或所设分数矩。这里实际正半径形状和整锥极限形状均具有二阶矩一，后者由[圆周能量协变](circle.md#休止系中的条件角平均)给出。

## 一份窄质量波包

令 $T\to\infty$，取 $w\ge w_0$，先允许 $w$ 固定。在对数质量 $x=\log m$ 坐标，选
$$
         g_w(x)=\sqrt w\, g(w(x-\log\sqrt2)),\qquad
                  g\in C_c^\infty(-1,1)
$$
为实归一波包，取 $\widehat g(0)\ne0$。一次质量框架以 $m^{2d-1}dm$ 为测度，故物理质量函数为 $m^{-d}g_w(\log m)$。再乘 $m^{iT}$、横向相位 $e^{iT k^2/(4p)}$ 和两个实归一光滑因子 $\varphi_w(p),\chi(k)$，分别支在 $|p-1|\le1/w,\ |k|\le1$ 内。所得单位向量记为 $\psi$，取初值
$$
                            \xi=e^{-iT H_0}\psi .
$$
$H_0=P_u$。按[贴边换元的频率反号](timelike.md#光面形状和无穷远探测器)，截面 $T$ 的实际标准化形状律恰为
$$
               \mathfrak n_{T,w}
                   =\int_\mathbb R
                       \mathfrak s(u(-t))\,|\widehat g_w(t-T)|^2dt,
       \qquad |\widehat g_w(t)|^2=w^{-1}|\widehat g(t/w)|^2 .        \tag{5}
$$
确实 $\sigma$ 与 $p,Y,\log R$ 无关，按正半径计算后只需对实频率积分，余量就是零半径部分。这里 $R$ 表实际半径。以 $p$ 加权归一化不改 (5)，因为截面 $T$ 的向量 $\psi$ 是乘积。

记 $Q_1$ 为含横向部分的一次光面二次矩。由质量导数和横向导数的平方范数有
$$
                     T^{-2}Q_1[\xi]
                                \le C\big(w^{-2}+w^2/T^2\big).      \tag{6}
$$
确实初值中横向自由平移已与 $\psi$ 的横向相位相消，横向导数只落在固定的 $\chi$，余下对数质量导数中大相位为 $iT(1-m^2/(2p))=O(T/w)$，小窗导数为 $O(w)$，得 (6)。

## 先比较两个有限截面

对固定 $w$，由[实边上盖](poisson.md#实边的零半径漏失)或[分数矩之前的估计 (4)](fraction.md#剖面亏损的积分上界)，(1) 已有 $b_o(t)\to0$，其中 $b_o(t)=1-\|u(t+i)\|^2$。按[有限截面的生成元](offset.md#高相位与整锥偏移)，
$$
  K_{2T}[\xi]-K_T[\xi]\le
       Q_1[\xi]/(2T)+(Q_1-Q_0)[e^{2iTH_0}\xi]/(2T).
                                                                    \tag{7}
$$
确实一次二次矩给精确抵消，只留下所写第一项；后两个真实亏损中取正项即可。末项为 $o_w(T)$。在质量导数的 Mellin 频率中，被乘 $b_o$ 的输入，除去 $p,k$ 因子及其公共相位，是
$$
   e^{-x}e^{i\varphi(x)}
        \big(g_w'(x)-d g_w(x)+i\varphi'(x)g_w(x)\big),\qquad
               \varphi(x)=Tx+Te^{2x}/(4p).
$$
平方范数为 $O_w(T^2)$，频率 $t<T/2$ 的部分按任意次分部积分可忽略，因 $\varphi'\ge T$。所以在 (7) 使用[整份测度运输](sample.md#结论)得
$$
             \mathcal W^2(\mathfrak m_T,\mathfrak m_{2T})
                                  \le C w^{-2}+o_w(1).              \tag{8}
$$

在 $T$ 截面的实际标准差 $R/T$ 小于一固定 $a_0>0$ 的概率是 $o_w(1)$，可取 $a_0$ 与大 $w$ 无关。具体地，在一次半径谱中，同一波包上
$$
   \big\|((R_1/T)^2-m^{-2})m^{iT-d}g_w(\log m)\big\|=O_w(T^{-1})
$$
由[一次微分式](../atlas/causal.md#标量的一次坐标)。这还可按任意固定次幂展开，每次对光滑紧支振幅付 $O_w(T^{-1})$ 误差。因此 $(R_1/T)^2$ 的谱律趋于 $m^{-2}$ 的谱律，由各阶矩收敛及后者紧支即得。在实际半径中各层尾概率不增，且两个二阶矩之差除以 $T^2$ 趋零，由刚才 $b_o(t)\to0$ 的同一计算，此处 $\varphi=Tx$。所以用同分位耦合，实际 $R/T$ 与一次 $R_1/T$ 的均方距离趋零。于是由[形状的精确代价](sample.md#形状的代价)，(8) 对两份标准化形状仍给 $C w^{-2}+o_w(1)$。

在 $2T$ 截面，$\varphi(x)=T(x+e^{2x}/(4p))$ 使实频率分散在固定比值窗口。其标准化形状律趋于 $\eta_\sigma$，且收敛按 $\mathcal W$ 成立。具体地，固定 $p$，频率 $Tt$ 的唯一驻点满足 $t=1+e^{2x}/(2p)$。由[单驻点计算](timelike.md#光面形状和无穷远探测器)，频率密度在变量 $t$ 上趋于一份有界紧支密度，收敛按 $L^1$，非驻段分部积分即可。由[标准磁通道 (2)](channel.md#结论)对每个连续形状测试，收敛到 $\eta_\sigma$ 的读数，因为 (1) 使该通道等于全部磁向量。再按 $p$ 积分即得形状弱收敛。标准化形状空间以弱拓扑看是均值零、二阶矩至多一的紧空间。弱收敛至二阶矩一的形状时，二阶矩必趋一，故也按 $W_2$ 收敛。因极限律几乎处处有此性质，且形状间距离有界，形状律弱收敛即提升为 $\mathcal W$ 收敛。可在共同概率空间用几乎处处收敛的耦合来读。

综上对每个固定 $w$，
$$
              \limsup_{T\to\infty}
                   \mathcal W^2(\mathfrak n_{T,w},\eta_\sigma)
                                       \le C/w^2 .                  \tag{9}
$$
这里 $C$ 不依赖所选的大 $w$。证明 (3) 时，将 $[-w(T),w(T)]$ 上的均匀概率与固定宽度 $w$ 的 $|\widehat g_w|^2$ 作卷积，改变量的总变差趋零。以 (9) 作用于所有被平均的中心 $T+s$，先送 $T\to\infty$，再送固定 $w\to\infty$ 即得。

## 有限矩下的定量版本

若偏移有 $\beta$ 阶绝对矩，$0<\beta\le1$，则对 $w_0\le w\le\sqrt T$ 有
$$
          \mathcal W^2(\mathfrak n_{T,w},\eta_\sigma)
                              \le C_\beta(w^{-2}+T^{-\beta}).        \tag{10}
$$
当 $\beta=1$ 时，由[整锥的图差](fraction.md#将光向动量固定为一)，
$$
              K_\infty[\xi]-K_T[\xi]\le
                         \gamma_o/(2\pi)+Q_1[\xi]/T ,
$$
因初值在一次空间。代入[整份测度运输](sample.md#结论)，用 (6) 和 $m/(2p)$ 的正下界得 (10)。这里极限侧的形状律精确是 $\eta_\sigma$，由一次压缩和 $p$ 与其交换。

对于 $\beta<1$ 按[有限截面的二进求和](fraction.md#有限截面的求和)，只须将 (7) 改为 $K_{2L}-K_L$，$L\ge T$。相位变成
$$
                \varphi(x)=Tx+(2L-T)e^{2x}/(4p).
$$
在固定支撑内 $\varphi'\ge c L$，其每阶导数为 $O(L)$。上文的质量导数平方范数至多 $C L^2$，在 $t<cL/2$ 部分分部积分 $N$ 次的绝对值至多 $C_N L(w/(L+|t|))^N$，可按需忽略。其余部分 $b_o(t)\le C_\beta L^{-\beta}$，故该项给 $O(L^{1-\beta})$ 的模增量。每个二进步的形状还原可推迟到整锥，用末端 $m/(2p)$ 的统一正下界。运输距离求和至多
$$
          C_\beta \sum_{L=T,2T,\ldots}
                  \left(\frac{\sqrt{Q_1[\xi]}}{L}+L^{-\beta/2}\right)
          \le C'_\beta(w^{-1}+T^{-\beta/2}).
$$
弱极限后按代价下半连续性即有 (10)。

## 从固定宽度到一个点

用 $y>0$ 固定。Poisson 配对和 $\|u\|\le1$ 给
$$
 \int |\widehat g_w(t-T)|^2
             \|u(-t)-u(-T+iy)\|^2dt
       \le C_{g,y} w\,\big(1-\|u(-T+iy)\|^2\big).                   \tag{11}
$$
因为 $|\widehat g_w(t-T)|^2\le C_{g,y}w P_y(t-T)$。末端亏损由[解析下盖 (1)](poisson.md#结论)或固定高度间 Schwarz–Pick 比较，在 (1) 下趋零，有 $\beta$ 矩时为 $O_y(T^{-\beta})$。形状谱律的总变差至多为两向量范数差的常数倍，补零原子也如此。形状距离平方有界。故先对固定 $w$ 将 (11) 和 (9) 合用，再送 $w\to\infty$，即得 (2)。定量时，(10)–(11) 给
$$
      \mathcal W^2(\mathfrak s(u(-T+iy)),\eta_\sigma)
             \le C_{\beta,y}\left(w^{-2}+T^{-\beta}
                                            +\sqrt{wT^{-\beta}}\right).
$$
取 $w=T^{\beta/5}$ 即得所述速率。另一个频率方向由 $j_0$ 的实结构和它保持光面形状得到。

最后取 $w=T^{\beta/3}$。按 (10)，从 $\mathfrak n_{T,w}$ 到 $\eta_\sigma$ 的平均平方形状代价为 $O(T^{-2\beta/3})$。从每个形状中再抽一个点，可用各自同分位耦合，因此相应平均测度的 $W_2^2$ 至多为这个量。由[休止方向的均值](circle.md#休止系中的条件角平均)和[远端窗的耦合](transport.md#静止磁窗的极限方向)，在 $X=o(T^{2\beta/3})$ 时得到 (4) 的平均版。

为从平均版回到单点，先取 $h\ge0$。写 $F_X=\int h(z/X)d\sigma(z)$，则 $0\le F_X\le C_h X^{-2}$，因每个形状都满足二阶矩界。把两个读数的平方根分别写为带权 $L^2$ 中 $F_X^{1/2}$ 作用于 $u(-t)$ 和常值 $u(-T+iy)$ 的范数，由 (11) 其差至多 $C_{h,y}X^{-1}\sqrt{w T^{-\beta}}$。乘 $X^{3/2}$ 后仍趋零。实 $h$ 分正负，复数再按实虚部拆分即可。这证明 (4)。
