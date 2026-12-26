# 任意偶数个活动端一起直接接合

**研究推导，待复核。** 取[各活动端自己的零方向](direction.md)的全部设定。以下结论适用于单质量宽或可积二荷纪录上的任一既定因果交错规则。固定部分匹配的大小，不要求所接活动点的响应有统一下界。

## 直接接合与保留余臂

选 $2k$ 枚未走臂组成 $T\subset A$。给其一个完全匹配 $\pi$，并取 $T\subset S\subset A$。设
$$
          d\nu_{\pi,S}=d\Lambda_{\pi,S}/W_S,\qquad
                       h_\pi=\|\nu_{\pi,A}\|.
$$
即每对直接相接一次，$S\setminus T$ 中其余编号仍各自到 $F$；分母始终是原先都到 $F$ 时的质量。$p$ 是该表所有桥都读完的余图。给 $T$ 中每个标签指定一个颜色，用至多 $d$ 种。记 $\mathcal P$ 为只接同色的所有完全匹配。全空时 $T=\varnothing$ 只取空匹配。

用 $Z$ 表任一实轴，$z$ 表任意两轴的复荷，实际半径及实色的 $\sqrt2$ 单位同[实轴检验](coordinate.md#实轴和零方向)。令
$$
           H_p(t)=\langle e^{tZ_F}\rangle_p,\qquad
             P_p(b)=\langle e^{D+b\bar z_F}\rangle_p ,
$$
$D$ 是固定非负时钟 $v$ 的正二荷。$G_0=G(F,F)$，$C=\alpha\int v(G*F)^2$。有
$$
 \boxed{\begin{aligned}
    \sum_{\pi\in\mathcal P}\int H_p(t)d\nu_{\pi,T}
          &\simeq e^{G_0t^2/2}\sum_{\pi\in\mathcal P}h_\pi
                            &&(d\le N-1),\\
    \sum_{\pi\in\mathcal P}\int P_p(b)d\nu_{\pi,S}
          &\simeq e^{Cb^2}\sum_{\pi\in\mathcal P}h_\pi
                            &&(d\le N-2).
 \end{aligned}}                                                      \tag{1}
$$
第一行在 $|S\setminus T|=1$ 时也可把 $T$ 换成 $S$ 作分母编号集，即用 $\nu_{\pi,S}$。第二行对任意 $S$，其 $b^{2l}$ 项乘 $l!$ 是末图上另开 $l$ 条桥，各读一次实际时间的总质量。均在复紧集一致、依报告概率比较。

取不同的对各有不同颜色，允许时每个和式只有一项。特别地，三分量时，任意四枚端点中的两对各自指定，若其它未走臂全留、全删或只留一根，指定配法的直接质量都渐近相同。这一结论不要求两对质量为单对质量的乘积。

## 用选择次数读实磁场

按[实轴检验 (5)](coordinate.md#有限格点费用与多项式)，沿报告列取极限，写 $P_{S,l}$ 为该文 $P_S(\delta)$ 的 $\delta^l$ 系数，$\delta=-1/t^2$。此处有两个 $P$，带下标集合的表示选择多项式，带下标 $p$ 的表示上面的二荷生成函数。按[实零点的次数界 (1)](critical.md#一份多仿射引理)，以所有 $P_{S,l}$ 为顶点值的多仿射延拓，其选择次数至多 $2l$。

给各个颜色选一根正交横轴，在 $T$ 上取关于这些方向的符号各一次，见[提取四枚不同的活动端](coordinate.md#提取四枚不同的活动端)。$S\setminus T$ 不取符号。每一份含 $T$ 全部 $2k$ 个符号的系数必须使用这 $2k$ 个标签，所以 $l<k$ 时为零，$l=k$ 时不依赖 $S\setminus T$ 是否存在。确实把选择多项式写成单项式之和，每个单项式的系数只用它支撑内的顶点值。

在 $S=A$ 读 $l=k$ 项时，[两端重读](meeting.md#把两根已读臂接成一条)可将一切末表 $H_p(t)$ 换成共同高斯值。这个次数中恰有 $k$ 对，因此只有 $T$ 内按同色的完全匹配能留下。$2k$ 份横轴的 $\mathrm i$ 乘积与 $\delta$ 的负号相抵，故此系数是 $\sum_{\pi\in\mathcal P}h_\pi$ 的极限。$S=T$ 时原多项式只到 $k$ 次，所选横轴也只能按同色直接互接，这就得到 (1) 第一行。若 $S$ 多一根，先在该标签上把两个相反符号的方向平均，只剩一枚纵轴 $Z$。它只能接一枚 $Z_F$，多出 $t$，多项式仍只到 $k$ 次，证明相同。

## 用选择次数读热算子

现在对 $T$ 中各标签在[两荷平面以外的各自角度](cross.md#只出现一次的角)取 $\theta_i$ 一次，在其它标签取角零。沿子列记
$$
      Q_S(u,\theta)=\lim \frac{e^{-C b^2}}{b^{|S|}}M_S(b,\theta),
                        \qquad u=1/b^2.
$$
这里 $M_S$ 是[一侧热算子与插入 (2)](direction.md#各自的零方向)。已知 $Q_S(0,\theta)=m_S=\prod_{i\in S}(1+2\theta_i^2l_i)$，见[倒场平方首项](join.md#关于倒场平方的一次系数)，其中 $l_i$ 是实际条件时间的极限。用选择多项式时，把第 $i$ 个选择变量除以 $1+2\theta_i^2l_i$，这是实角下的正常数。于是以 $Q_S(-\delta,\theta)/m_S$ 为顶点的多仿射延拓在 $\delta>0$ 上满足 Rayleigh，常数项一，次数 $l$ 的系数有选择次数至多 $2l$。这里只用[实零点引理](critical.md#一份多仿射引理)中关于 $P$ 的部分，不需线性二荷扰动。

取所需 $2k$ 枚角各一次，不受 $m_S$ 影响。各角只出现一次时必须直接和另一枚这样的角相接，而且该直接桥没有额外标记。用彼此正交的 $d$ 根横轴，所得系数为
$$
       (-2u)^k\lim\sum_{\pi\in\mathcal P}
                       \int e^{-C b^2}P_p(b)d\nu_{\pi,S}.
$$
这些非负系数整函数可先在复紧集统一取子列，理由是[接合积分紧性](direction.md#所有系数都紧)。由选择次数，低于 $k$ 次的 $u$ 项均消失，$k$ 次项不依赖 $S\setminus T$。高于 $k$ 的项也没有，因为上式把 $b$ 取到零时至多有 $2k$ 阶极点。因此和式极限不依赖 $b$，也不依赖 $S\setminus T$。取 $S=A,b=0$ 即得 (1) 第二行。

## 未接合的再一根余臂

若另有 $m\in S\setminus T$，则
$$
 \boxed{\quad
  \sum_{\pi\in\mathcal P}\int L_m(v) P_p(b)\,d\nu_{\pi,S}
           \simeq e^{C b^2} l_m\sum_{\pi\in\mathcal P}h_\pi
          \quad}                                                     \tag{2}
$$
在 $d\le N-3$ 时成立。若 $d\le N-2$，只需 $S=T\cup\{m\}$ 也成立。此处 $l_m=\mathbb E_A L_m(v)$。

仍取 $T$ 中每角一次，另取 $\theta_m^2$。除去 $(-2u)^k$ 后原 $Q_S$ 的这份系数为
$$
       2\lim\sum_{\pi\in\mathcal P}
                    \int L_m(v)e^{-C b^2}P_p(b)d\nu_{\pi,S}
         +u\lim\sum_{\pi\in\mathcal P}\sum_{j\in S\setminus(T\cup\{m\})}
                    \int e^{-C b^2}P_p(b)d\nu_{\pi\cup\{mj\},S}.
$$
因 $m$ 只能带标记接 $F$ 或无标记接另一枚零角。这里除过以后最多是关于 $u$ 的一次多项式，因为除以前的低次项按选择次数消失，且在 $b=0$ 的极点阶数给出次数上界。除过以后的常数是 $2l_m\sum_{\pi\in\mathcal P}h_\pi$，因为归一到 $Q_S/m_S$ 后其 $u^k$ 级不允许出现 $2k+1$ 个角，恢复 $\theta_m^2$ 只能从因子 $1+2\theta_m^2l_m$ 来。最后对新增的 $\{m,j\}$ 单独给一根横轴，用 (1) 第二行知所有乘 $u$ 的积分不依赖 $b$；若没有这种 $j$ 就直接略去。余下整函数在 $b=0$ 无极点，故第一项恰为常数，即 (2)。

## 逐格时间与实磁场

还有 (1) 第一行的格点插入版本。取 $S=T$，$d\le N-1$，区分一种颜色 $a$。以 $\pi_a$ 表该配法中两端都是 $a$ 色的对。记 $\mathcal B_\pi,\mathcal T_{ij;\pi},c_x$ 如[实轴检验 (1)](coordinate.md#结论)，积分改在 $d\nu_{\pi,T}$。则
$$
   \boxed{\quad
      t^2\sum_{\pi\in\mathcal P}
            (\mathcal B_\pi(t;x)-h_\pi c_x)
        \approx 2\sum_{\pi\in\mathcal P}\sum_{ij\in\pi_a}
            (\mathcal T_{ij;\pi}(t;x)-\mathcal T_{ij;\pi}(0;x)).
          \quad}                                                     \tag{3}
$$
右侧对哪种颜色被区分不敏感。若还有空轴可作区分色，右侧可取零。$\approx$ 仍指先在格点上取绝对值，再以时钟权求和得到依概率小量。

证明只需在[逐格选择次数 (9)](coordinate.md#从逐格次数限制得到可以求和的次数限制)取 $2k$ 枚横色的符号各一次，用区分色作其中的 $e_0$ 方向。$Y_l$ 的选择次数至多 $2l-1$，故所有 $l\le k$ 项消失，插入多项式原 $t$ 变量中只留常数。格点二荷要么两根腿都接纵场，要么两根腿接一对区分色的活动端，分别给左侧和右侧的带场读数。与在零场的值比较即 (3)。这里 $h_\pi$ 在格点误差里可取全表接合的量，因为只用到和 $\sum_{\pi\in\mathcal P} h_\pi$，已经由 (1) 识别，而且 $\sum_x\phi_x c_x$ 紧。
