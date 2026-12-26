# 弱磁通尺度的对数长度与单极二点的严格幂次

**研究推导，待复核。** 取原 GG 在 $t>0$ 的[任一连续单侧真空](../current/unique.md#结论)，格距极限在长波之前。$S_b(x)$ 为总荷 $b,-b$ 在 $x,0$ 的二点，使用[含逐点常数的定标](../current/puncture.md#同一份原格族)，$b\in\mathbb Z\setminus\{0\}$。令
$$
        \Lambda(R)=c_e^2 R f_t(R^{-2}),\qquad
        f_t(u)=\int_{[0,\infty)}\frac{u}{u+M^2}\,d\rho_t(M)
$$
来自[单位磁通的二点谱](../gauge/spectrum.md#从法向读数取零横动量)。$R$ 是物理长度，$\Delta_b$ 为[短距行列式指数](../lattice/fusion.md#布朗回路的有限部分)。

## 结论

存在绝对常数 $\eta,\alpha>0$，使对每个这样的处方和 $b$ 有
$$
    \boxed{\quad
      S_b(x)\le \frac{C_b}{|x|}
         \exp\left\{-\frac{\alpha}{1+\Delta_b}
             \int_1^{|x|}\mathbf1_{\{\Lambda(s)\le\eta b^2\}}
                                                   \frac{ds}{s}
              \right\},\qquad |x|\ge1 ,
       \quad}                                                       \tag{1}
$$
**前提是单点平台为零**。$C_b$ 可依赖真空、模型和电荷。无需单极旋转不变性或没有质量相变。若所积集合向无穷延伸，前提自动成立，因而在 $\limsup_{R\to\infty}\Lambda(R)<\eta b^2$ 时
$$
            \boxed{\quad
              S_b(x)\le C_b |x|^{-1-\alpha/(1+\Delta_b)} .
            \quad}                                                  \tag{2}
$$
特别在[有限横向系数](../gauge/spectrum.md#两个随质量单调的量) $\chi_t<\infty$ 的一侧，(2) 对全部非零整数荷同时成立。对固定 $b$，由质量序还可用同一上界控制更小质量处的二点。没有从这里得到指数衰减。

前提自动成立的断言来自 $\Lambda(R)\ge c_e^2 R w_t$ 与[点平台强迫 Maxwell 原子](../match/phase.md#点荷的有序判据)。$\chi_t<\infty$ 时 $\Lambda(R)\le\chi_t/R$。若 $\liminf\Lambda=0$，则 (1) 中所积集合有无穷对数长度，因为 $f_t(vu)\le\max(1,v) f_t(u)$。这也由 (1) 排除了任何非零 $1/|x|$ 首项。若 $\Lambda$ 有限上极限，则所有充分大的整数 $|b|$ 各自具有 (2) 的严格幂次。

## 下降量

在单点平台为零时定义
$$
 \begin{gathered}
         A(R)=R S_b(R e_1),\quad M(R)=\sup_{s\ge R} A(s),\\
         \delta_b=\frac{\alpha}{1+\Delta_b},\qquad
         B(R)=\max\left\{R^{-\delta_b},
                  \sup_{1\le s\le R}(s/R)^{\delta_b}M(s)\right\}
                                     \qquad(R\ge1).
 \end{gathered}
$$
由[各层预测到单侧极限 (2)](../match/phase.md#点荷的有序判据)及轴向正转移的单调性，
$$
     M(R)\le C A(R),\qquad S_b(x)\le
                    C A(|x|/C')/|x|\qquad(|x|>0).                  \tag{3}
$$
$C,C'$ 绝对。首式中 $s$ 在 $R$ 与固定倍 $R$ 之间时用轴向单调性，再远用预测。$M$ 连续不增，$B$ 连续不增，$R^{\delta_b}B(R)$ 不减。因此 $\log B$ 是 $\log R$ 的 Lipschitz 函数。凡 $M(R)<B(R)$，在一个小邻域内 $R^{\delta_b}B(R)$ 恒定，因为提高上确界所需的新值均未达到当前纪录。

只须证有一组共同 $\eta,\alpha>0$ 使对每个处方和 $b$，充分大的 $R$ 都有
$$
        \Lambda(R)\le\eta b^2\quad\Longrightarrow\quad
                                  M(R)<B(R).                       \tag{4}
$$
积分 $\log B$ 的导数，坏尺度只用它不增，再用 (3)，区间端差一个常数倍的费用由 $C_b$ 吸收，就得到 (1)。


## 若有任意远的纪录

若 (4) 失败，取 $\eta_j=\alpha_j=1/j$，每个 $j$ 选一份处方与非零 $b_j$，有任意大的违反 $R_j$。只需充分大的 $j$。写 $A_j=A(R_j)$，$\delta_j=1/(j(1+\Delta_{b_j}))$。由 $M(R_j)=B(R_j)$ 和 (3)，
$$
   A_j\ge c R_j^{-\delta_j},\qquad
   A(s)\le C A_j\max\{1,(R_j/s)^{\delta_j}\}
                      \quad(s\ge1),\qquad
   \Lambda(R_j)/b_j^2\le 1/j .                                     \tag{5}
$$
下文每个含模型或荷数常数的负幂误差先在这份处方选好以后，用违反长度任意大使之小于 $1/j$。

考虑分离二点
$$
                  K_j(z)=\frac{R_j}{A_j}\,S_{b_j}(R_j z).
$$
在 $|R_j z|\ge C'$ 有
$$
           0\le K_j(z)\le C |z|^{-1}\max\{1,|z|^{-\delta_j}\}.
                                                                    \tag{6}
$$
有一子列使 $K_j$ 在原点外局部一致趋于 $K$，$K(e_1)=1$，
$0\le K(z)\le C/|z|$，且
$$
                 K(z)=\frac{1}{4\pi|z|}
                              \int e^{-m|z|}\,d\sigma(m),\qquad
                              0<\|\sigma\|<\infty .                \tag{7}
$$
说明可变定标时的论证。在任一远离零的紧集按最大坐标留出固定比例的投影空带。端点的反射平方是 $K_j$ 在相应轴上的值，故在 (6) 下有共同上界。正转移和[联合谱锥](../current/puncture.md#将接触词整组平移)给各固定阶导数的共同局部上界。各固定正距离处两套镜面的反射正性都可传递。再对 $K$ 用[标量两点的复旋转](decay.md#分离点极限的旋转)，输入只需刚得到的 $C/|z|$ 和两套正转移。具体在任一法向正时间 $s$ 的两端向量用轴值 $C/s$，其余位置可沿面平移。于是径向性成立。按[横向积分证明](horizon.md#谱测度)得 (7)，总质量由全体 $z\ne0$ 的 $C/|z|$ 上界控制。这里证明的是**放大后的极限**旋转不变，没有预设原正物理距离的点函数全旋转。


## 在正角概率中实现二点

每个 $j$ 用[缩团修正 (1)](collapse.md#公式)，总荷 $b_j$，单位形状与 $\delta>0$ 固定以后令
$$
       \lambda_j=R_j^{-1/(2(1+\Delta_{b_j}))}.
$$
取该处方的一份充分细原格近似，格距 $\epsilon_j$，步长数 $r_j=R_j/\epsilon_j$。以 $\psi$ 表宏观测试，置
$$
      B_j(\psi)=\sqrt{R_j/A_j}\ r_j^{-3}
             \sum_x\psi(x/r_j)D_{\lambda_j,\epsilon_j}(x) .
$$
称号 $B_j(\psi)$ 表随机变量，与上节的确定数 $B(R)$ 有别。每枚读数局域，固定物理宽度在宏观坐标趋零。将证
$$
       E B_j(\psi)\overline{B_j(\varphi)}
                    \longrightarrow\iint
                         \psi(z)\bar\varphi(w)K(z-w)\,dz\,dw .       \tag{8}
$$

* 离开对角且物理间距超过固定常数，按[有号缩团误差 (4)](collapse.md#保持长距离的系数)，去格距后相对于 $K_j(z-w)$ 的加法误差至多
$$
          C_j\frac{\lambda_j^{1/2048}}{A_j|z-w|}
                              =o(1)/|z-w|.
$$
  这里 $C_j$ 仅依赖第 $j$ 份处方与单位形状，选择 $R_j$ 时用
  $\delta_j<1/(4096(1+\Delta_{b_j}))$。扩大固定物理间距门槛以确保 (6)，其常数也可先在该处方中固定。于是以 $C(|z-w|^{-1}+|z-w|^{-3/2})$ 作可积支配。
* 两心距离在上述固定物理值内，按[缩团的普通二矩 (3)](collapse.md#同一团的二阶矩)及 Cauchy–Schwarz，积分或格和的总贡献至多
$$
     \frac{C_j\lambda_j^{-2\Delta_{b_j}}}{R_j^2 A_j}
                   \le C'_j R_j^{-1+\delta_j}=o(1)
$$
  乘固定支撑上两窗一致范数之积。固定门槛的体积已计入 $C_j$。这正是对任意高荷都使用同一物理半径的局部修正的理由。

每个 $j$ 先固定 $R_j,\lambda_j$，再将格距取得充分小。分离处在当前所需的有限紧集上有一致收敛，近处只取二矩上界。故 (8) 并不需要整个固定盒的角概率已有唯一连续极限。可逐步覆盖所有紧支测试与整数平移近似，先在半径 $j$、一阶范数至多 $j$ 的测试上取有限网，再用上述一致范数控制。真实磁通只用[六个窗](critical.md#判据)，同时要求其方差逼近该固定 $R_j$ 的连续值，误差趋零。这是在每个物理尺度上独立选择热力学后的格距，同一处方内未调换两次极限。

## 有界探针的矛盾

(7) 给 $\lim_{s\downarrow0}sK(sz)=\|\sigma\|/(4\pi|z|)$。由[小尺度的调和核判据](zoom.md#只在小尺度要求调和核)，每份 $|B_j(\psi)|^2$ 一致可积。确实 $B_j$ 取整体荷 $b_j$，其模长中性；由[角与边量的中性混合](sector.md#固定一份不变角)，模长的局部函数满足所需的投影条件。原层的最大相关在去掉不变分量后成立，常数与 $b_j$ 无关。这些条件在逐层单侧律上用[单侧真空的实面混合](../current/layer.md#结论)和[联合角表示](parallel.md#两份边缘和空间反射)即可，也可在每个固定层用足够近的普通质量实现当前有限组条件。

选[有界角窗判据](critical.md#判据)中两个小立方内的非负非零光滑测试 $\psi,\varphi$，支撑留有余量。由 (7)–(8)，二点极限严格正。将两个读数各用 $P_H(z)=z/\max(H,|z|)$ 截断，第二端另取共轭。由平方一致可积性，可取一个有限 $H$ 使这两个模至多一的标号的配对在所取子列有正下界。第一端的转动荷仍为 $b_j$。故六个固定磁通窗中至少一个满足
$$
                    E_0(X,v_i)^2/b_j^2\ge c>0 .
$$
另一方面，[逐窗谱上界](critical.md#无平台整数荷的下界)使每一个左边至多 $C_i\Lambda(R_j)/b_j^2+o(1)$，由 (5) 都趋零。矛盾。这证明了共同常数的存在，未给数值最优值。
