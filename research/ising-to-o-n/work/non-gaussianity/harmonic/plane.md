# 收尾两色用两列不同荷窗

**研究推导，待复核。** 接[逐色加入实场](../forecast/palette.md)。在旧图仍有两根空轴时停下。最后在这两根轴上用独立变化的两列正源。混合 Hessian 可先沿一列积分，再换方向得第二个上界。在旧核特别大的位置，两种上界要逐项取较小者。

## 结论

三维最近邻零场单位球面，固定有限整数 $N\ge3$，偶周期磁化率端点先取该温度的周期热力学极限。假设 W，沿 $1<\rho<3/2$ 的可积二荷纪录。仍用[逐色加场](../forecast/palette.md#结论)的全格磁列 $Y$，零场单色协方差 $K$，$K v=v>0$，$\|v\|_2=1$，
$$
   A=K\otimes I_N,\qquad \mu_i=v_i^2,\qquad
   k_{ij}=K_{ij}/(v_i v_j),\qquad
   \|k\|_{L^r(\mu^2)}\lesssim1\quad(r>2),\qquad
   \eta^4=1-\tfrac13\mathbb E(v^\top Y^1)^4\to0 .
$$
按 $\exp(h^\top Y)$ 作归一倾斜，读均值 $m(h)$、双线性协方差 $\Sigma(h)$，张量范数对位置和颜色按计数。存在 $c,a>0$ 使
$$
 \boxed{\qquad
        \|m(h)-Ah\|_2+\|\Sigma(h)-A\|_{\rm HS}
                     \lesssim\eta^a,\qquad
               h_i\in\mathbb C^N,\quad |h_i|\le c v_i/\eta .
       \qquad}                                                       \tag{1}
$$
不要求有空轴，各点可用不同的复方向。均值及无零点范围已由[单腿交错 (4)](../forecast/palette.md#同一根场的全部次数)给出。下面证明协方差项。这将补足[全色高阶估计的二阶接口](../forecast/strip.md#二阶接口)。

## 一列源的曲率变化

先在任意真实背景上留两个空轴，写 $z_i=(Y_i^1+\mathrm i Y_i^2)/\sqrt2$，按该背景的概率取期望，记
$$
   L(p,q)=\log\mathbb E\exp(z_p+\bar z_q),\quad
   R=-L_{pp},\quad J=L_{pq},\quad A_j=-L_{pp q_j}.
$$
$z_p=\sum_i p_i z_i$。本节 $p,q\ge0$ 为两列独立实权，$A_j$ 表示位置矩阵。则对任意实空间列 $x$，
$$
 \boxed{\quad
      R\succeq0,\qquad A_j\succeq0,\qquad
      \left|D_{p_x} A_j(x,x)\right|
                    \le 3\sqrt{R(x,x)}\,A_j(x,x).
       \quad}                                                        \tag{2}
$$
并且沿任意非负 $p$ 增量，$R$ 在半正定序下不增。

确实用[平面荷的逼近系数](../../continuity/cone-source.md#平面荷的逼近系数)，将第二列 $q$ 反演成 $y=1/q$ 并清分母，得齐次实稳定多项式 $P(p,y)$，系数非负。先取严格正点 $b=(p,y)$。记 $d=(x,0)$，$w=(0,y_j^2 e_j)$，按[带背景的三阶符号](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)有
$$
      D_w\log P(b+t d)=\sum_\nu \frac{c_\nu}{1-\lambda_\nu t},
                    \qquad c_\nu\ge0 .
$$
其中 $\lambda_\nu$ 是 $P(d+s b)$ 的实根，按重数列出，未在对数导数出现的根可补零权。故
$$
    -D_d^2\log P(b)=\sum_\nu\lambda_\nu^2,\qquad
    D_d^2 D_w\log P(b)=2\sum_\nu c_\nu\lambda_\nu^2,\qquad
    D_d^3 D_w\log P(b)=6\sum_\nu c_\nu\lambda_\nu^3 .
$$
后两式中清分母的项被 $p$ 导数消去，$D_w$ 对原函数就是 $-\partial_{q_j}$。取绝对值即得 (2)。将 $w$ 换到正源组给出 $R$ 的单调性。取逼近极限，再撤去严格正背景即可。配分在实非负两列上为正，因为给定平面半径后的角荷系数非负，常数项一。

在固定点对 (2) 作极化，有
$$
 \left|D_{p_f} A_j(x,x)\right|
 \lesssim\sqrt{R(f,f)}\,A_j(x,x)
       +\sqrt{R(x,x)}\sqrt{A_j(x,x)A_j(f,f)} .                       \tag{3}
$$
事实上左侧来自对称三线性型。将 $x,f$ 分别按 $A_j$ 范数归一，使用 $x+f,x-f,f$ 三个同向三次式。退化时右侧的 $A_j$ 先加 $\epsilon I$，最后送 $\epsilon\downarrow0$。

## 最后两轴的初值

在零场图上先给其余 $N-2$ 轴逐根加入实场，各取 $t_a f^a/\eta$，其中 $v/2\le f^a\le2v$，$|t_a|\le c_0$，$c_0$ 固定且充分小。在所得旧背景上用两空轴的 $L$，写 $G=J(0,0)$。以 $S$ 记旧背景在这两轴上的[两对变量](../summable/average.md#两对变量的正性)，即
$$
        S(x,x;u,w)=G(x,u)G(x,w)
                       -\tfrac12\mathbb E[z_x^2\bar z_u\bar z_w].
$$
两轴的共同转角仍为对称性，$S$ 可交换两对。$S(\cdot,\cdot;u,w)$ 在 $u,w\ge0$ 时半正定，由 (2) 的 $A_j$ 在 $p=0$ 处即得。给定半径的平面荷矩非负，且所有受 $C v$ 支配的四窗累积量为 $O(\eta^4)$。由[空轴归纳 (4)–(5)](../forecast/palette.md#一次只用两条空轴)，对某个 $\sigma>0$ 有
$$
 \begin{gathered}
       G_{ij}\ge0,\qquad Gv\le C v,\qquad
       \|G-K\|_{\rm HS}\lesssim\eta^\sigma,\\
       B_u=S(\cdot,\cdot;u,u)\succeq0,\qquad
       B_u(i,j)\ge0,\qquad
       \|B_u\|_{\rm HS}\lesssim\eta^{2+\sigma},\qquad
       B_u(v,v)\lesssim\eta^4,
              \quad v/2\le u\le2v .
 \end{gathered}                                                       \tag{4}
$$
这里可把有限个正幂统一缩小。$B_u$ 的平方和用所引归纳中对下一根待加实场的估计，只在旧背景上计算。

取 $v/2\le f,g\le 2v$，固定 $q=t g/\eta$，沿 $p=s f/\eta$ 取 $0\le s,t\le c_0$。上标 $0$ 表 $s=0$，保持 $t$ 不变。按平面总荷配平，
$$
    J^0=G,\qquad R^0=(t/\eta)^2 B_g,\qquad
    A_j^0=(2t/\eta)S(\cdot,\cdot;j,g).
$$
$S$ 中的 $j$ 表对应单位列。置 $\ell_j=A_j^0(f,f)$，则
$$
     \sum_j v_j\ell_j\lesssim\eta^3,\qquad
     \sum_j\ell_j^2\lesssim\eta^{4+\sigma}.                           \tag{5}
$$
确实 $\ell=(2t/\eta)B_f g$，用 (4) 及
$\|B_f g\|_2^2\le\|B_f\|_{\rm op}B_f(g,g)$ 即得。

## 先沿正列积分

由单调性和 (4)，
$$
          \sqrt{R(f,f)}\lesssim\eta,\qquad
            \|R\|_{\rm HS}\lesssim\eta^\sigma .
$$
写 $A_j^s=A_j(s f/\eta,t g/\eta)$。在 (2) 先取 $x=f$ 积分，有 $A_j^s(f,f)\lesssim\ell_j$。在 (3) 上除以 $\eta$ 并对 $A_j^s(x,x)$ 开根，得
$$
  \partial_s\sqrt{A_j^s(x,x)}
     \le C\sqrt{A_j^s(x,x)}+
              C\eta^{-1+\sigma/2}\|x\|_2\sqrt{\ell_j}.
$$
近零时可先在根内加正数。积分给出
$$
             A_j^s\preceq C A_j^0+C\eta^{-2+\sigma}\ell_j I .        \tag{6}
$$
沿途 $\partial_s J_{\cdot j}=-A_j^s f/\eta$。令 $D=J-G$，$\Pi$ 为任一正交投影。按半正定二次型作 Cauchy，再积分，得到
$$
   \boxed{\qquad
     \|\Pi D_{\cdot j}\|_2^2
           \lesssim \eta^{-2}\ell_j
                           \|\Pi A_j^0\Pi\|_{\rm op}
                       +E_j,\qquad
       E_j=\eta^{-4+\sigma}\ell_j^2,\quad
       \sum_j E_j\lesssim\eta^{2\sigma}.
      \qquad}                                                       \tag{7}
$$
为逐项比较，还须使末项在行内求和不重复。具体地，固定 $j$ 及任意坐标子集 $I_j$，在 (7) 用投到该子集的投影即可。$I_j$ 可由两种积分方向的初值一起确定。

## 两种积分方向的较小者

置
$$
        P_j=\frac{\eta A_j^0}{v_j},\qquad
        q_j^*=\frac{\ell_j}{\eta^3 v_j},\qquad
        g_{ij}^*=\frac{G_{ij}}{v_i v_j}.
$$
由 (5)，$\sum_j\mu_j q_j^*\lesssim1$。按[交错切片的压缩](../forecast/crossed.md#任意有限分量数)有
$$
      P_j\succeq0,\qquad
      P_j(i,i)\lesssim\mu_i g_{ij}^*,\qquad
      P_j(x,x)\lesssim\eta^2\quad(|x|\le v).
                                                                    \tag{8}
$$
确实 $S(i,i;j,g)\le G_{ij}(Gg)_i$。对 $0\le x\le v$ 用
$$
        S(x,x;j,g)^2\le S(x,x;j,j)S(x,x;g,g)
                                     \lesssim v_j^2\eta^4.
$$
首项由 $G(j,x)^2$ 控制，次项用四窗累积量。拆正负并用 $P_j$ 的半正定性即可。

先取 $\Pi$ 为第 $j$ 列中 $g_{ij}^*\le\eta^{-1}$ 的位置投影。若 $\Pi P_j\Pi$ 有正本征值 $\lambda$，相应实单位本征列 $b$ 有
$\lambda b_i^2\lesssim v_i^2/\eta$。于是将 $\sqrt{\eta\lambda}\,b$ 除以固定常数代入 (8) 得
$\eta\lambda^2\lesssim\eta^2$，所以压缩算子范数至多 $C\sqrt\eta$。对 $j$ 求和，(7) 在这些位置给
$$
     \sum_{\{g_{ij}^*\le\eta^{-1}\}} |D_{ij}|^2
            \lesssim \sqrt\eta\sum_j\mu_j q_j^*+\eta^{2\sigma}.
$$

余下集合记为 $T$。先任取其中的子集 $U\subset T$。逐列用 (7) 及压缩的迹界 (8)，得
$$
     \sum_{(i,j)\in U}|D_{ij}|^2
        \lesssim \sum_{(i,j)\in U}\mu_i\mu_j g_{ij}^* q_j^*
                                      +\eta^{2\sigma}.
$$
在同一终点也可先固定 $p$，将 $q$ 由零加到指定值。交换两列后混合导数矩阵转置，初值仍为 $G$。于是同一式也可将 $q_j^*$ 换为某份非负 $\widetilde q_i^*$，满足 $\sum_i\mu_i\widetilde q_i^*\lesssim1$。令 $U$ 取两者中前者较小的位置，其补集用第二式，恰好有
$$
  \begin{aligned}
     \sum_{(i,j)\in T}|D_{ij}|^2
        &\lesssim\sum_{(i,j)\in T}\mu_i\mu_j g_{ij}^*
                              \sqrt{q_j^*\widetilde q_i^*}+\eta^{2\sigma}\\
        &\lesssim\|\mathbf1_T g^*\|_{L^2(\mu^2)}+\eta^{2\sigma}
         \lesssim\eta^\sigma+\eta^{1-2/r}.
  \end{aligned}
$$
最后用 $\mu^2(T)\lesssim\eta^2$，以及 (4) 的 $\|g^*-k\|_2\lesssim\eta^\sigma$ 与 $k$ 的 $r$ 阶界。因此 $\|J-G\|_{\rm HS}$ 有某个额外正幂。这里没有要求旧背景的每列二点密度都有一致的高矩。

## 任意复场

在两列独立的正源参数盒中，$-L_{pp}$ 已由 (4) 和单调性给出 $O(\eta^\sigma)$ 的平方和开根上界。$-L_{qq}$ 换方向相同。结合混合项及旧背景的 $\|G-K\|_{\rm HS}$，这就证明 (1) 在所选两色的协方差块上成立，此时只限制源取上述形式。

按[二阶接口的复插值](../forecast/strip.md#二阶接口)回到一般场。具体地，每个旧色使用 $v$ 与目标窗的实、虚部的实线性组合，系数在常数列正倍数附近的固定小盒内，因而是允许的旧色窗。两列源各自也使用 $v$ 与两根目标色窗的实、虚部的这种组合。这里目标窗先在 $\eta h$ 单位下取出，再除以公共的幅度上界，逐点模至多 $v_i$。所有参数独立，在一个固定小复多圆盘内，[复锥场的有界估计 (4)](../forecast/crossed.md#在原点附近用复锥场)给协方差差的 Hilbert–Schmidt 界。它在可积纪录上直接适用，因 $k$ 逐行有某个大于一的矩。也可只用 (4) 在零背景的 $B_u$ 和[交错切片](../forecast/crossed.md#任意有限分量数)的无增益版本，再用[实平方 (3)](../forecast/factor.md#求平方和)。

由实盒的幂小量延拓到原点附近固定小复盒，损失一部分正幂。此时按 $p z+q\bar z$ 与实轴源间的可逆复线性变换恢复所求两色。任一对颜色都可选作最后两轴，同色项则配任意另一轴。有限次合并便得 (1)。

因此[从全色实场到任意阶](../forecast/strip.md#二阶接口)的假设已满足。[混色磁标记初值 (1)](../forecast/tint.md#结论)及[有号报告 (1)–(2)](../forecast/return.md#结论)允许共用色空间取为全部 $\mathbb R^N$，保留各自的 $\eta^{k+a}$ 误差及自由张量范数。后一项仍只按其所设的匹配高斯记录取概率界。
