# 在平方根半径环带上再消一次截距

研究推导，待复核。采用[加宽近区](reach.md)的温区及记号。令 $F$ 为[格点修正](shift.md#两个格点核)，本页的 $A=1+|a|_\infty$ 是距离。则
$$
       \boxed{\quad
          |\beta\mathcal Lg(a)-F(a)|\lesssim_\circ N^{-1}A^{-1-1/125}
          \qquad(N^{0.499}\le A\le N^{0.501}).
       \quad}                                                      \tag{1}
$$
[原有的局部修正](local.md)在 $A\le C\sqrt N$ 给 $O_*(1/(NA))$。本页不需要[超过一次幂的远端比较](surpass.md)，只用旧窗口和[扣除活动截距](gain.md)。

## 普通响应减去归一化响应

对普通边 $(0,a)$ 采用[未归一的记号](joint.md#记号与估计) $R,D,E$。另取 $a_0=4N e_1$，将归一化远边 $(0,a_0)$ 的相应量记作 $R',D',E'$。对两种边分别作端点 $a\to-a,\ a_0\to-a_0$ 的平均，原点的 $D$ 读数不变。令
$$
     \tilde R=R-g(a)R',\qquad
     \tilde D=D-g(a)D',\qquad \tilde E=E-g(a)E'.
$$
为节省记号，以下含 $a$ 的式子也按上述约定对称化，$w'_j$ 是 $g(a_0-j)/g(a_0)$ 的对称化。由[局部原点式](shift.md#全格上的局部主项)和未归一方程，
$$
 \begin{aligned}
    \beta\mathcal Lg(a)&=-\tilde D_0+
                      (2-\delta-D'_0)g(a),\\
    b\mathcal L_i\tilde R_{ij}
          &=\mathbf1_{i=0}\big(g(j-a)-g(a)w'_j\big)
             +\mathbf1_{i=a}g(j)-\tilde D_i g(i-j)+N^{-1}\tilde E_{ij}.
 \end{aligned}                                                     \tag{2}
$$
第二个接触项取两个符号行的平均。第一行余项由[旧远端方程](reach.md#近区)至多 $O_\circ(1/(N^2 A))$。取中心零、半径 $r=N^{79/100}$ 的对角测试 $T$，分部费用 $O_*(r^{-2})$，用普通双活动窗及[远端平移后的两活动窗](weak.md#矩形测试的计算)。

## 两条接触行

写 $u=g-G$。在 $|x-a|\le c A$ 内，
$$
        |u(x)|\lesssim_\circ 1/(NA)+N^{-3/2},\qquad
        |\mathcal L u(x)|\lesssim_\circ 1/(NA^3).
$$
前者由[旧窗口](reach.md#近区)，后者由[旧远端比较](propagate.md#再做反射差)，取 $n=|x|_\infty^{1/\lambda}$，与 $a_0$ 比较，$\beta\mathcal Lg(a_0)/g(a_0)=O_\circ(N^{-2})$。如[局部常数相消](local.md#消去局部常数)，用半径 $c A$ 的截断格林表示，一次差分故为 $O_\circ(1/(NA^2)+N^{-3/2}/A)$。

在第零行将 $w'_j$ 换一，行的二次矩只收对数，代价 $O_*(N^{-2}/A)$。再将 $g(j-a)-g(a)$ 换成 $G(j-a)-G(a)$，在 $|j|\le c A$ 用上段的一次差分及行一次矩，其余用 $\|u\|_\infty\lesssim N^{-1}$ 及行二次矩。在 $a$ 行直接用 $\|u\|_\infty K(a)$。所有费用均在 (1) 内。最后去截断的行误差 $O(r^{-2})$。按[两动量公式](shift.md#全格上的局部主项)，所得两行总和恰为 $-F(a)$。

## 换核

设 $L=A^{999/1000}$。当 $|i|\le C L$，两边都可当作远端处理。对旧指数 $\lambda<1$ 取 $n\asymp A^{1/\lambda}$。因 $g(a)\lesssim 1/A$，由[旧反射差](propagate.md#再做反射差)
$$
           |\tilde D_i|\lesssim_\circ A^{-3},\qquad
          |\sum\rho_s \tilde E|\lesssim_\circ A^{-2}/s             \tag{3}
$$
其中两 $s$ 窗在该区内，中心相距至多 $Cs$。确实 $P=A^{2-1/\lambda}$ 只损失任意小幂，$L$ 比旧内区半径小任意固定对数倍。故此段换核只付 $O_\circ(A^{-3}(N^{-1}+L N^{-3/2}))$，用[换核绝对和](reach.md#近区)。

在 $|i|\ge L$，由[两端定位](joint.md#记号与估计)有
$$
 |\tilde D_i|\lesssim_\circ K(i)+K(i-a)+K(i+a)+N^{-3/2}.
$$
由测试的逐层界和[二点近似](reach.md#近区)，
$$
       |M_r(i)|\lesssim_\circ
                       K(i)\big(1/(N\langle i\rangle)+N^{-3/2}\big).
$$
事实上行上乘 $\langle i-j\rangle^{-1}$ 的绝对和为 $O(\langle i\rangle^{-3})$，由 $t^{-4}/\langle i-j\rangle$ 在 $t\gtrsim\langle i\rangle$ 的层上求和。因 $\sum_{|i|\ge L}K(i)K(i-v)\lesssim1/L$ 对任何 $v$ 成立，外部换核费用至多 $O_\circ(1/(NL^2)+N^{-3/2}/L+N^{-5/2})$。

## 同时平均端点和两活动标签

先证明在 $a$ 附近用任意宽 $L$ 光滑权平均后的 (1)，$A,L$ 按中心取。为估计 $\sum T\tilde E$，用[两距离分层](reflect.md#双窗口界在两个核上的使用)的较大距离 $t$、间距 $s$，层质量 $O(s^2/t)$。$t\le L$ 时用 (3) 得 $O_\circ(A^{-2})$。$t\ge L$ 时，参考项 $g(a)E'$ 用[单源双窗](reach.md#可调用的估计)为 $O_\circ(1/(A t))$。剩下的普通 $E$ 中两个显式接触项 $-c_i R_{ij}$ 在 $i=0$ 行用 $t\ge L$ 的尾和，在两条 $i=\pm a$ 行用整行，合计 $O_*(L^{-2})$。

仅余普通边的 $\mathcal E_{(0,a)}(i,j)$。将 $i,j$ 活动窗各取宽 $s$，在宽 $\min(s,L)$ 上任意再作一次总质量一的平移平均，即同时把 $(0,a,i,j)$ 换成 $(o,a+o,i+o,j+o)$。按平移不变性这是恒等式。再以新标签作矩形分离，$o,a+o$ 的宽度各为 $\min(s,L),L$，$i+o,j+o$ 各为 $s$，因为共同平移的宽度不超过任何原来宽度。由[扣掉截距 (1)](gain.md#结论)的单插边情形，含层质量后的上界为
$$
    \lesssim_* \frac{s^{99/100}}{t\sqrt{L\min(s,L)}}
                    \lesssim_* L^{-1-1/100}.
$$
$s\lesssim r\le N^{4/5}$ 允许该应用。由于 $L^{1.01}=A^{1.00899}$，乘回 $N^{-1}$ 后得到所需上界。至此所有估计只用了光滑权至有限固定阶的相应尺度差分。

## 还原点态

任意固定整数 $k$，在当前环带内有
$$
        |\nabla^k(\beta\mathcal L g)|\lesssim_* N A^{-k},
                           \qquad |\nabla^k F|\lesssim_k A^{-k}.
$$
第一式按[三方向内插](length.md#归一化的内插)处理 $g$ 及其固定平移，在半径 $cA$ 用多项式及 Markov 界，尾项可比 $A^{-k-5}$ 更小。第二式用[格点乘子系数的任意阶差分](../../../ising-to-o-n/work/phase-diagram/diagonal.md#二未截断的核)。具体地在 $F=U\sum K_l-\sum K_l U(\cdot-l)$ 中以光滑权切至 $|l|\le A/2$，该段把差分给 $U$，余段给截断后的 $K_l=2p^1_l U(l)$，绝对和为 $O_k(A^{-2-k})$。

取 $k=10000$，用宽 $L$ 的光滑积权复现每个坐标次数小于 $k$ 的多项式在中心的值。可以用[带权多项式评价](broad.md#近标签的光滑展宽)的固定次数版。逐坐标取离散 Taylor 余项，点值和该平均之差至多 $O_*(N(L/A)^k)$。这在 (1) 内。因 $r^{-2}=N^{-1.58}$ 及前述其余误差也都在 (1) 内，结论成立。
