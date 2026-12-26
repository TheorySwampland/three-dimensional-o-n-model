# 任一光面开盒的低频检验

**条件定理，研究推导待复核。** 取[物理单磁测试](probe.md)的三维自由 XY、W、$H_0=P_u,\ p=P_v,\ Q_0=P_{y^2}$ 和 $F_b^0(T),U_x(T),D_T^0$。固定 $T>0$，置
$$
        \alpha=1-2d,\qquad N=\frac{e^{\alpha T}-1}{\alpha},
                 \qquad \tau=1-e^{-T}<N .
$$
以下用一次有界算子的范数下界代替[边界能量的一致上盖](label.md#用时间平均恢复磁点)。未从 W 证明所需下界。

## 结论

任选若干实光滑紧支剖面 $f_j$，取
$$
                   z=(p,\sqrt{Q_0},P_{f_1},\ldots,P_{f_m}).
$$
选一个联合谱投影非零的有界开盒 $O$，其中 $p$ 的闭段远离零。给定 $\lambda>0$ 定义收缩
$$
       B_\lambda=\int_{\mathbb R}
              \frac{\sin^2(Nx)}{\pi N x^2}
                   U_{x/\lambda}(T)^*U_{-x/\lambda}(T)\,dx .         \tag{1}
$$
这是原空间的强积分，$x=0$ 取值任意。核非负、积分一，在频率区间 $[-2N,2N]$ 外 Fourier 变换为零。若存在任一列 $\lambda\to\infty$ 和 $\epsilon>0$，在该列的所有充分大 $\lambda$ 均有
$$
 \boxed{\qquad
       \|B_\lambda \xi\|\ge\epsilon
       \quad \left(
       \|\xi\|=1,\quad\operatorname{supp}_z \xi\subset O,\quad
                \|(H_0-\lambda)\xi\|\le\lambda^{4/5}
             \right),
      \qquad}                                                       \tag{2}
$$
则全阶磁共形。可把 $4/5$ 换成任一固定的 $\beta\in(3/4,1)$。只需给出某个下界，无指定数值。可另行限制输入有全部 $H_0$ 矩。

同样的输入上也可用正实热步。固定任一 $\theta>0$，若沿给定的列对上述输入一致有
$$
                      \|F^0_{\theta/\lambda}(T)\xi\|^2
                                 \ge e^{-2\theta N}-o(1),           \tag{3}
$$
则也有全阶共形。这里 $\theta$ 无需趋零。下文用[光向复制](../copy/pair.md)将两种检验各自转为 $D_T^0\le N H_0$。与[实时间相位传输](../copy/pulse.md)相同，测试只在单份空间提出。

## 多份乘积的限频

在右半平面取
$$
          Y(b)=F^0_{\bar b}(T)^* F^0_b(T),\qquad
          Y(ix)=U_x(T)^* U_{-x}(T)\quad(x\ne0).
$$
由[物理热步的分解](probe.md#横向自由因子)知 $Y$ 有界全纯，范数至多一，虚轴非零处边值是酉。固定单位向量 $v$，记 $h=H_0[v]\in(0,\infty),\ D=D_T^0[v]\in[0,\infty]$。令
$$
             y_n(b)=Y(b/(nh))^{\otimes n}v^{\otimes n}.
$$
对 $\Re b>0$，有
$$
       \left\|y_n(b)-e^{-2bD/h}v^{\otimes n}\right\|
                                    \longrightarrow0 ,             \tag{4}
$$
$D=\infty$ 时指数项读成零。先证实 $b>0$。$Y(r)$ 在实 $r>0$ 为正收缩，且
$$
                \lim_{r\downarrow0}
               \frac{1-\langle v,Y(r)v\rangle}{2r}=D.
$$
故 $D=\infty$ 时 $\|y_n(b)\|^2\le\langle v,Y(b/(nh))v\rangle^n\to0$。若 $D<\infty$，由[实时间差的正积分](probe.md#横向自由因子)，
$$
       \int_{\mathbb R}\|(1-Y(ix))v\|^2\frac{dx}{x^2}=4\pi D.
$$
用 $Y$ 的 Poisson 公式，得 $\|(1-Y(r))v\|=o(\sqrt r)$。确实在 $|x|<\delta$ 上用 Cauchy，核 $r|x|/(r^2+x^2)$ 的 $L^2$ 范数至多 $C\sqrt r$，另一因子由上式在 $\delta\downarrow0$ 时趋零。远段为 $O(r/\delta)$。所以
$$
     \langle v,Y(r)v\rangle=1-2rD+o(r),\qquad
                   \|Y(r)v\|^2=1-4rD+o(r).
$$
在两式取 $r=b/(nh)$ 后取 $n$ 次方，比较内积和范数平方即得 (4)。对复 $b$，把 (4) 中向量差与任一列单位向量配对。所得标量全纯函数一致有界且在正实轴趋零，故在开半平面紧段一致趋零。取能读出范数的单位向量列即得原断言，包含张量阶数变化的情形。

记 (1) 中的核为 $w(x)$，延拓为整函数，$w(0)$ 取可去值。若 $D/h\ge N$，则对任意正数列 $\lambda_n$ 及任一固定单位向量 $\eta$，
$$
        \left\|\int_{\mathbb R}w(x)
           (Y(ix/\lambda_n)\eta)\otimes y_n(ix)\,dx\right\|
                                                   \longrightarrow0.
                                                                    \tag{5}
$$
将积分线移至 $x-it$，$t>0$，从而 $ix$ 换为 $t+ix$。先移一个正小量再撤去，因边界非零处连续且被积向量有界，$w$ 在每条固定宽带内有可积尾。原积分上极限由 (4) 及支配收敛至多为
$$
        e^{-2t D/h}\int_{\mathbb R}|w(x-it)|\,dx
                   \le \frac{e^{-2t(D/h-N)}}{N t}.
$$
送 $t\to\infty$ 得 (5)。这个移线容许 $\eta$ 没有任何 $D_T^0$ 界。它也避免在虚轴对 $y_n(ix)$ 取逐点极限。

## 盒内的乘积输入

若不共形，由[时间平均的磁点判据](label.md)及[物理纤维分解 (4)](probe.md#横向自由因子)知存在单位 $v$ 满足 $D_T^0[v]>N H_0[v]$。确实，反设物理域上 $D_T^0\le N H_0$，取紧正 $p$ 波包及 $k$ 趋零波包与任意质量输入的乘积，即有 $D_T\le N H$，给共形。可使 $v$ 有正紧 $p$ 及有界 $Q_0$ 支撑、任意阶 $H_0$ 矩。先截 $p$，用 $\sqrt{Q_0}$ 光滑截断及[余弦平滑](../copy/window.md#热传播)按 $H_0$ 形式图范数逼近，再用 (4) 所引的实时间积分下半连续性保留严格号。这里 $h=H_0[v]>0$，因为在[实际一次空间](../atlas/causal.md#三种半径)以外，$k$ 同样是 Lebesgue 因子，$p>0$ 上无零 $H_0$ 本征向量。

由[开盒平滑](../copy/window.md#保持传播范围的平滑)可取一枚单位 $\eta$ 支在 $O$ 的紧内盒，有全部 $H_0$ 矩。固定 $\beta\in(3/4,1)$，取 $2(1-\beta)<a<1/2$。给定 $\lambda\to\infty$，置
$$
             n=\lfloor\lambda^a\rfloor,\qquad
             \delta=nh/\lambda .
$$
以[物理推进](curvature.md#光向移远及推进)将 $v$ 变为 $v_\delta$，使 $p,Q_0,P_{f_j}$ 乘 $\delta$，$H_0$ 乘 $\delta^{-1}$。在 $n+1$ 份上取
$$
                          \Xi=\eta\otimes v_\delta^{\otimes n}.
$$
各光面读数相加，$\sqrt{Q_0}$ 在求和后取平方根。因 $n\delta\to0$，总支撑仍在 $O$ 的一个紧内盒中。又由独立份的方差相加，
$$
            \|(H_0^{\rm sum}-\lambda)\Xi\|
                      \le C_{\eta,v}(1+\lambda/\sqrt n)
                                           =o(\lambda^\beta).
$$
$U_x$ 由 $H_0,Q_0$ 的有限酉乘积给出，替换为张量和后恰是张量幂。在 $v_\delta$ 上撤去推进时 $Y(ix/\lambda)$ 变成 $Y(ix/(nh))$。因此 (5) 给
$$
                          \|B_\lambda^{\rm sum}\Xi\|\to0 .
$$
式 (3) 的热测试也失败。正实 $Y(\theta/\lambda)$ 取张量积，矩阵元至多为
$$
                  \langle v,Y(\theta/(nh))v\rangle^n
                                \longrightarrow e^{-2\theta D/h}
                                          < e^{-2\theta N}.
$$
这里正实 $Y$ 的张量性质可直接用分解热步，或在虚轴按酉乘积后由 Poisson 积分取得。

## 回到单份

每个 $\lambda$ 只需传递有限份。取[光向复制的代表列](../copy/pair.md#有界连续函数)，先乘支在 $O$ 内并在紧内盒等于一的光滑读数截断，再作 $g(\epsilon\sqrt{H_0})$ 平滑，$g$ 偶 Schwartz、$g(0)=1$ 且 Fourier 变换紧支。按[有限传播](../copy/window.md#热传播)，充分小的 $\epsilon$ 保持支撑在 $O$。以固定 $\epsilon$ 读平滑后的范数及 $H_0$ 图范数，二者均由有界连续函数的矩阵元给出。在 (1) 的范数平方展开为双积分后，每个实时间酉词同样可传递，再用支配收敛。热测试的矩阵元也可用虚轴 Poisson 公式传递。最后在张量和上令 $\epsilon\downarrow0$，有 $H_0^{\rm sum}$ 图收敛。故每个充分大的 $\lambda$ 都有单份归一化测试满足支撑与能宽条件，且 (1) 的范数可逼近张量结果至任意精度，(3) 亦同。这分别反驳 (2) 与 (3) 的假设，得证。
