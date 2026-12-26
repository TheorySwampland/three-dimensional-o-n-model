# 维三变分在有噪声报告上的真密度

**研究推导，待复核。** 取[维三响应](insertion.md)的三维共形基场 $P$、$1/2<\Delta<1$、有限径向谱带。把内部和空间全正交不变的维数三原初态 $A$ 的响应按方差单位归一，记为 $\mathcal V(A)$。若缩放度相同而选另一单位，只差 $N$ 的倍数。以下用有限个真场与高斯噪声的局部单项式之和逼近其有噪声密度，不用假设该方向积分成场族。

## 结论

给定一份[短表](../exit/globe.md#扩大的短盒距离)，总支在 $B_m$，$m\ge2$。窗的一阶界及单位球重叠数有共同上界。可把直径条件放宽到直径任意而 $\|X_j\|_p\le C_p$、每个点至多有固定个窗相碰，且窗总数 $O(m^3)$。记
$$
     X_j=\Phi(\varphi_j),\quad Y_j=X_j+Z_j,\quad
     Y\sim p,\quad Z\sim N(0,I),\quad F=G(X),\quad
     G(v)=\mathbb E_Z f(v+Z).
$$
实坐标展平。给有界可测 $f$，则
$$
           \mathcal V(A)(F)=\mathbb E[f(Y)v_A(Y)],
               \qquad \mathbb E v_A=0 .
$$
有 $\delta>0$ 和固定 $C,B$，使
$$
       \boxed{\quad \|v_A\|_{L^{2+\delta}(p)}
                            \le C m^B \|A\| .\quad}                  \tag{1}
$$
对任意固定阶数 $j$，取略小的共同 $\delta$ 后，任意 $j$ 次坐标偏导均有此界，$B$ 可增大。限制到子表时 $v_A$ 正是对该子表的条件期望。允许再加一个测量窗的一阶变动，即对一组 $\dot X_i$ 加入
$$
         \mathbb E\left[\sum_i Z_i\dot X_i\ \middle|\ Y\right],
                                                                    \tag{2}
$$
其中 $\dot X_i$ 也读真场，所有固定矩至多 $C_p m^B\|A\|$。这是对磁窗的链式法则。特别适用于共形换图时磁维数的权变化。以下先设 $\|A\|\le1$。

## 一枚小球

按[径向准备](band.md)在单位球内取实磁多项式 $H$，两种正交群不变，使 $[H]$ 在 $[0,3]$ 上的投影恰为 $A$。于是 $\mathbb E H=0$。可在有限维空间上线性选取，$H$ 的每个固定矩有界。$H_{r,x}$ 是移到 $x$、缩为半径 $r$ 的普通真场读数。令
$$
           n_F(x)=\sum_i\varphi_i(x)\cdot
                                 \langle\Phi(x)\partial_i G(X)\rangle ,
     \qquad N(F)=\int n_F(x)\,dx .
$$
固定小的 $\eta>0$，严格低于[粗表响应](../exit/broad.md)的壳余量、正能隙以及三以上的能隙。对 $|f|\le1$，$\|f(Y)\|_2=\omega$ 和任意小 $\theta>0$，有
$$
 \begin{aligned}
 &\Bigg|r^{-3}\int_{|x|\le 10m/r}\langle H_{r,x}F\rangle\,dx
                      -c_H(r) N(F)-\mathcal V(A)(F)\Bigg|\\
 &\hspace{35mm}\le C_\theta m^B\omega^{1-\theta}r^\eta ,
    \qquad c_H(r)=4\pi\lambda_A\log(1/r)+c_H .                       \tag{3}
 \end{aligned}
$$
$\lambda_A$ 是[单腿主系数](insertion.md#单磁腿附近)。$c_H$ 含所选磁单位的常数。

说明 (3)。在 $|x|\le 4m$，记 $F_{>s,x}$ 是删去 $B_s(x)$ 内全部磁窗部分后的测试。选固定大常数 $c$，从 $s=cr$ 起逐圈望远镜展开。对 $F_{>cr,x}$ 的配对，把 $[H]$ 分成 $A$ 和其余高能态。前者恰给 $r^3\langle A(x)F_{>cr,x}\rangle$。对后者，沿[终面 (1)](terminal.md#加权配对)的壳计算，在 $s_j=2^jcr$ 上首项是
$$
                  s_j^3 c_j n_F(x),\qquad
                  |c_j|\le C(r/s_j)^{3+\eta_1}
$$
其中 $\eta_1>\eta$。每壳误差至多
$C_\theta\omega^{1-\theta}(r/s_j)^{3+\eta_1}s_j^{3+\eta}$。这些计算对 $[H]-A$ 只用于 $s_j$ 与窗分开的情形，低态 $A$ 可直接用点态，或按[粗表单壳估计](../exit/broad.md#点腿与近端积分)先准备。最内球 $F-F_{>cr,x}$ 只用普通多项式 $H$，给 $r^3 c_* n_F(x)$ 和 $O_\theta(\omega^{1-\theta}r^{3+\eta})$。各系数只取决于比值 $s_j/r$ 和 $H$。补齐收敛的常数级数，得到一项与 $r$ 无关的 $n_F(x)$ 系数。对点态 $A$ 仍须从 $cr$ 到零的逐壳对数扣除，每个二进壳给 $4\pi\lambda_A\log 2$ 乘 $n_F(x)$，余量 $O_\theta(\omega^{1-\theta}s_j^\eta)$。这一步用[点态版本](../exit/broad.md#外端与测试系数)，不要求 $f$ 有导数。一般非径向测试由内部平均及同一估计处理。

在 $|x|>4m$ 可直接分成 $A$ 和高能态。从支撑两端分别传播至 $|x|/3$，取共同正能隙 $d_0>\eta$。点态配对至多 $C m^{d_0}\omega |x|^{-3-d_0}$，高能项除以 $r^3$ 后再多付 $(r/|x|)^{\eta_1}$。故漏掉的点态尾及全体高能尾均满足 (3)。以上估计在 $r$ 足够小时使用；小半径门槛只依赖共同窗界与 $\theta$，其余固定区间可扩大常数。

## 从局部和取密度

置
$$
     U_r=r^{-3}\int_{|x|\le10m/r}H_{r,x}\,dx
                        -c_H(r)\sum_i Z_i X_i,\qquad
                   v_r(Y)=\mathbb E[U_r\mid Y] .
$$
对 $N$ 用一次高斯分部积分。对事件 $E$ 用 (3) 两次，得
$$
     |\mathbb E[\mathbf1_E(v_r-v_{r/2})]|
              \le C_\theta m^B r^\eta\,p(E)^{(1-\theta)/2}.
$$
这里 $E$ 在报告表上，故按正负超水平集分别代入，得到 $v_r-v_{r/2}$ 的弱 $L^{2/(1+\theta)}$ 界。因而对任意固定 $a<2$，取 $\theta$ 充分小即有
$$
               \|v_r-v_{r/2}\|_a\le C_a m^B r^\eta .
$$
另一方面 $U_r$ 的任意固定阶范数至多 $C_p m^B r^{-6}$，由普通矩和积分域体积立即得到。以 $a$ 充分接近二和第四阶作插值，得某个 $\delta_0>0$ 使
$$
        \|v_r-v_{r/2}\|_{2+\delta_0}\le C m^B r^{\eta/2}.
$$
沿二进半径相加即得 (1)，并有同阶截断小量。由 (3) 所得极限给所有有界测试，故与小球准备无关，子表条件期望关系也由定义立即得到。

## 报告偏导

对每个 $r>0$，$v_r$ 的任何固定阶导数在任意固定阶矩下都至多 $C_{j,p}m^B r^{-6}$。微分卷积商，分子是给定 $Y$ 后 $U_r$ 乘残差 Hermite 多项式的条件均值，另加 $U_r$ 中显含噪声的微分项。分母的对数导数是残差矩多项式。由条件 Jensen 和固定矩即得，同理处理 (2)。另一方面，沿任意有限个坐标总长度不超过一的平移，取 $2+\delta_1<2+\delta_0$，由高斯平移密度比的共同高矩，
$$
    \|(v_r-v_{r/2})(Y+h)\|_{2+\delta_1}
                              \le C m^B r^{\eta/2},\qquad |h|\le1 .
$$
要取 $j$ 次导数，作步长 $r^\alpha$ 的高阶差商，先取 $j\alpha<\eta/4$，再取余项阶 $k$ 使 $k\alpha>7$。由前面的导数大界及同样的平移公式，得到差的导数在 $L^{2+\delta_1}$ 至多 $C_j m^B r^{\eta/4}$。相加即可。因 $p$ 在有限表上有处处正的光滑密度，可在分布意义下识别这些导数，固定表上还可选光滑版本。

最后，若将信号降幅至 $\sqrt t X$，$0<t<1$，可在原报告上作 $Y'=\sqrt t Y+\sqrt{1-t}\xi$，$\xi$ 为独立标准高斯。新表的密度 $v_A'$ 恰等于 $\mathbb E[v_A(Y)\mid Y']$，用 $\sqrt t\dot X$ 作 (2) 的额外权变化时仍成立。这个交换性只沿真实高斯通道，不用比较两份不匹配的场。
