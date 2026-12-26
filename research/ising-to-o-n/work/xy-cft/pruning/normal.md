# 平面上任意紧支法向速度的正型

**条件定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$ 取 W、U、H、(P)。采用[反射空间的记号](flux.md#配对与结论)。先在实线性域 $\mathscr S$ 上作型配对。正侧词取距中面有正间隙的磁迹，各腿高度互异，允许空词。也允许对每个高度用光滑体窗作平均，各高度区间互离。不同词之间不要求层距。此域在反射空间稠密。$f=E[F\mid X],g=E[G\mid X]$，$X$ 为整个水平中面芽。

## 结论

对 $h\in C_c^\infty(\mathbb R^2;\mathbb R)$，取 $d>0$ 小于所用各腿到中面距离的四分之一。取紧支光滑速度 $v$，支在 $|z|<d$，在 $|z|<d/2$ 为
$$
                           v(x,z)=(z\nabla h(x),-h(x)).
$$
可乘 $z$ 的镜偶截断，以下用这样的选择。则
$$
 \boxed{\qquad
    Q_h(f,g)=-\int_{z>0}
           \partial_j v_i(y)
               \langle T_{ij}(y)(F-\vartheta F)g\rangle\,dy ,
       \qquad h\ge0\quad\Longrightarrow\quad Q_h(f,f)\ge0 .
       \qquad}                                                       \tag{1}
$$
$Q_h$ 为对称型，线性依赖 $h$，不依赖延拓所用的 $d$ 和截断。由整面分隔，在第一项可把中面预测换成下侧的原词。第二项中保留两份分别的预测。具体地，(1) 右边的读法是
$$
     -\int_{z>0}\partial_j v_i(y)
            \left(\langle T_{ij}(y)F\,\vartheta G\rangle
                    -E[u_z^{ij}(x) f g]\right)dy,                 \tag{2}
$$
其中 $u_z^{ij}(x)$ 为 $T_{ij}(x,z)$ 的反射向量。两个配对先作差再积分。

反射向量同[迹的实现](potential.md#反射空间的实现)，每个分量在正高度有二阶矩；带一枚法向指标时，反射 Gram 矩中须给张量同时作反射。(2) 是由 $T_{33}$ 发出的**去掉真空乘法项**的型，具体有
$$
 \boxed{\qquad
      Q_h(f,g)=-\int h(x)\langle T_{33}(x,0)F\vartheta G\rangle\,d^2x
             +\lim_{\epsilon\downarrow0}
                     E\left[f g\int h(x) u_\epsilon^{33}(x)\,d^2x\right].
       \qquad}                                                       \tag{3}
$$
尚未断言等时真空向量在二阶中有极限。

## 边界极限与对称性

$T$ 对称，$\operatorname{sym}\nabla v=O(z)$，故由[镜奇带权差 (3)](odd.md#绝对收敛的意义)得 (2) 绝对收敛。这还说明若在延拓中加入一份支在两侧腿之间、在零面附近严格为零的速度，则取对称梯度的同一配对不变，直接用守恒分部积分即可。

只积 $z>\epsilon$，对 $F\vartheta G$ 项及 $u_z^{ij}$ 各用一次守恒。后一项可先配 $fg$，在严格正高度对局部应力作位置微分。两项都只剩 $v_i(x,\epsilon)T_{i3}(x,\epsilon)$ 的边界值，符号见 (2) 的负号。第一项直接取极限。第二项须去掉
$$
                 \epsilon \sum_{i=1}^2\int
                           (\partial_i h)(x)u_\epsilon^{i3}(x)\,d^2x .
$$
这个向量在二阶中有界并弱趋零。事实上
$$
    E[u_\epsilon^{i3}(x)u_\epsilon^{j3}(y)]
                       =-\langle T_{i3}(x,2\epsilon)T_{j3}(y,0)\rangle .
$$
对 $x$ 的积分恒为零，由守恒使其在正间距不变，趋于无穷时为零。关于 $x-y$ 的一次矩因切向中心反演为零。二点模由[精确二点式 (3)](../separated/curl.md#带迹应力的二点分离与严格自旋二信号)上盖为 $C(|x-y|^2+4\epsilon^2)^{-3}$。在一端测试函数扣去常数和一次项后，二次余项的积分至多 $C_h\epsilon^{-2}$，乘上 $\epsilon^2$ 即有界。与任一正时间余量词的配对趋零，因为留有固定正间距。由稠密性得弱收敛。故有 (3)。第一项只依赖反射向量，由[移动中面及单射性](flux.md#三个半空间通量)。两项均关于 $f,g$ 对称，因而得到所说独立性及对称性。

## 变形方片的预测平方

先固定一份 $F$ 或固定有限线性组合。取 $R\gg1$，$R^a\le r\le R$，$a>0$ 稍后确定。在平面上取间距 $\delta=R^{-J}$ 的同一格网，保留完全位于 $[-r,r]^2$ 的方格，每格内缩 $25s$，其中
$$
       s=\delta^{1+\eta}/100,\qquad
       w=\delta^{32},\qquad \lambda=w^{1+\omega}.
$$
取 $\eta>0$ 充分小，再取 $J$ 充分大使 $J\eta>10$。在各片 $2w$ 邻域取[小片报告](patch.md#报告与结论)，共用一份平稳计划，所得 $Y_r$ 相互嵌套。在 $F$ 的正高度以[斜率试验](slope.md#试验和结论)的独立报告 $Z$ 和乘积测试 $\widehat F$，给定真场的平均为 $\bar F$。取[平面共形坐标](jet.md#变形及报告)，此处 $D=32J$、$N>(D+2)/a$。对实参数 $t$，$g_t$ 与场权均在 $Z$ 上不动。定义
$$
       m_{r,t}=E_t[\widehat F\mid Y_r],\qquad
       a_r(t)=E_t[m_{r,t}^2],\qquad N_0=\|f\|_2^2 .
$$
在 $0\le t\le c/r$ 且 $h\ge0$ 时，
$$
             a_p(t)\le a_r(t)\le N_0+C R^{-4},\qquad R^a\le p\le r .
                                                                    \tag{4}
$$
前式只用同一测量的嵌套。后式因中心面像的高度为 $-t h(x)\le0$，白报告只读高度 $Cw$ 以下真场，按[一侧预测上界 (3)](positive.md#一侧的预测上界)的同一热时间估计即可。在 $|t|\le c/r$，[平滑位移的高阶导数 (2)](jet.md#变形及报告)给出 $|a_r^{(k)}(t)|\le C r^k(r/w)^\xi$，其中 $k$ 可预先任取，$\xi>0$ 可预先任意小，取 $\omega$ 充分小。

对任意固定 $1<b<q$ 还一致有
$$
     |a_r(0)-N_0|\le C r^{-b},\qquad
                 \|m_{r,0}-f\|_2\longrightarrow0 .                 \tag{5}
$$
用[平面预测 (3)–(4)](slope.md#零处的预测)，把其中的真方片换为 $[-r/2,r/2]^2$ 内所有保留小片的并。出远盒误差仍为 $C r^{-b}$。额外漏缝在普通桥比较中只付缝总面积 $C r^2 s/\delta$，见[从片集回到整面](half.md#从片集回到整面)。这一费用小于 $C R^{-8}$；所用磁窗都在与 $r$ 无关的固定盒内，故按首次到面平移计数时切向端点差的求和常数不随 $r$ 变。由指数差商仍有任意小的幂损失。补入小片的真角时，宽 $w$ 的完整保护只须逐小格使用，片数是 $R$ 的固定幂。于是同一预测平方下界给出 (5) 首式。再由 $E[\bar F m_{r,0}]=a_r(0)$ 以及[整带预测 (3)](slope.md#零处的预测)知 $E[f m_{r,0}]=a_r(0)+o(1)$，得到第二式。全部预测有统一高矩。

## 减去每片的非刚性部分

现在 $h$ 无须非负。要证
$$
                  a'_r(0)=-2 Q_h(f,f)+o(1)
                        \qquad (R^a\le r\le R).                    \tag{6}
$$
记 $m=m_{r,0}$，$m^+$ 为关于中面镜偶的部分。按[斜率 (6)](slope.md#对斜率作一次投影)，$a'_r(0)=2E[S_v(Y_r,Z)\widehat F m]-E[S_v(Y_r)m^2]$。一阶得分镜奇，因为 $v$ 在镜面反射下变号。又 $\|m-m^+\|_2=O(\sqrt w)$，同该文 (5)。由上述高阶界的一阶版本，可将 $m$ 换为 $m^+$，第二项成为零，整体误差为 $o(1)$。

对一枚保留方片 $K_i$，中心 $a_i$。在零面 $Dv(a_i)$ 反对称，令
$$
           p_i(y)=v(a_i)+Dv(a_i)(y-a_i),\qquad
           b_i=v-p_i .
$$
$p_i$ 是刚性速度，$b_i$ 在半径 $C\delta$ 的盒中模至多 $C\delta^2$，梯度模至多 $C\delta$，且 $\operatorname{sym}\nabla b_i$ 在零面为零。对只在这片报告上施加 $b_i$，磁权取 $\Delta\,\operatorname{div} b_i/3$，仍有[逐小片费用 (1)](patch.md#报告与结论)的 $C\delta^{2+\alpha}$ 上界，测试为 $\widehat F m^+$。核实所需变化如下。

* [粗白壳](patch.md#从粗白壳补到实际精度)上，只须用 $b_i$ 及其上述 Taylor 界替代绕片心的特殊共形速度。切到零后的速度和权在 $\delta$ 单位仍有公因子 $\delta$，其余 Lipschitz 界至多为 $(\delta/s)$ 的固定幂。
* 逐级精化后，裁掉的历史和保留的历史仍用同一物理速度。保留表都在纯 $b_i$ 速度处。在 $\delta$ 单位，去掉速度公因子 $\delta$ 后使用[只取一阶的薄板界 (4)](jet.md#仅用零处一阶时)。在每个厚度 $u$ 上，自然长度是 $u\delta^\gamma$ 的固定倍数，$\gamma=32\omega$，且 $u\lesssim s$。故 $\delta^\gamma\ge(u/\delta)^{\gamma/\eta}$，可取 $\gamma/\eta$ 足够小。每步费用至多 $C_\xi\delta^{1-\xi}$，$\xi$ 任意小。
* 试验的总直径现在是 $\delta^{-1}$ 的固定幂。它只在[有保护的裁剪](patch.md#可以把两个外端的精度放大)的任意快降误差中出现。最后的[镜奇近远估计](patch.md#与远处配对)允许其余中面白表在整带上，且 $F$ 保持在固定盒内。故 $\alpha$ 可与 $r,R$ 无关。

只有在 $h$ 的固定紧邻域内才有非零的 $b_i$，需处理的片数为 $O_h(\delta^{-2})$。取镜偶 $\chi_i$，在 $K_i^{+2s}$ 为一，在 $K_i^{+3s}$ 以外为零，梯度至多 $C/s$。于是
$$
         \tfrac12 a'_r(0)
             =E[S_{v_*}(Y_r,Z)\widehat F m^+]+o(1),\qquad
                       v_*=v-\sum_i\chi_i b_i .                    \tag{7}
$$
这个速度在各片附近为刚性，在正侧磁窗附近为零。

令 $B'=E[m^+\mid\Phi]$，反射后不变，且 $B'\to f$ 于每个固定有限阶。它只用零面宽 $3w$ 内的真记录。由[片外 Ward (7)](half.md#去掉各小片自己的二次运动)中固定报告的多项式逼近和单应力 Ward，(7) 主项恰为
$$
  \int_{z>0}\left[
       (1-\sum_i\chi_i)\partial_j v_k
                 -\sum_i(\partial_j\chi_i)(b_i)_k\right]
             \langle T_{kj}(y)(\bar F-\vartheta\bar F)B'\rangle\,dy .
                                                                    \tag{8}
$$
不需接触项，因为在每个测试附近速度的对称梯度都为零。此处 $v$ 紧支。

在 $0<z<3s$ 且有非零系数的位置，距报告片至少 $s$。用[小片四周 (8)](half.md#小片四周的项)，配对模至多 $C s^{-2+\alpha_1}$，$\alpha_1>0$。第一项对称梯度为 $O(s)$，第二项至多 $C\delta^2/s$，总体积 $O_h(s)$，故该部分至多 $C_h(s^{\alpha_1}+\delta^2s^{-2+\alpha_1})=o(1)$，先取 $\eta$ 充分小。对 $3s\le z<\rho$，$\rho$ 固定小，按[带宽估计 (7)](odd.md#靠近中面)及 $\operatorname{sym}\nabla v=O(z)$，总计 $O_h(\rho^{\alpha_1}+s^{-1-\epsilon}\sqrt w)$。在其余固定分离紧集上用各固定阶收敛换回 $f,F$，再令 $\rho\downarrow0$。这证明 (6)。

## 取导数的符号

现在令 $h\ge0$。对 $u_r(t)=N_0-a_r(t)$ 使用[小板的迭代 (4)](positive.md#由近处的预测下界迭代)。该证明的全部输入为 (4)、(5)、(6) 及任意预定阶导数上界。故选 $1+3\epsilon<b$ 后，有
$$
         |u_R''(t)|\le C R^{1+\epsilon},\qquad 0\le t\le c/R .
$$
先取 $b,\epsilon$ 并决定迭代所需的 $a$、阶数，取 $\eta$ 充分小，$J$ 充分大，再定坐标精度阶 $N$、损失幂 $\xi$ 和 $\omega$。代入 $t_R=R^{-1-2\epsilon}$，得到
$$
       -C R^{-4}\le N_0-a_R(t_R)
                    =2t_R Q_h(f,f)+o(t_R).
$$
故有 (1) 的正性。还得到在这批参数下沿 $t_R$ 取的真实报告斜率。对光滑高度平均，可先按有限和证明，再用 (2) 中的统一可积上盖作两侧积分。也可对原来的 $\widehat F$ 取有限和后对斜率等式作极化。
