# 一团同号四点亏损直接迫使分离两流非零

**原格推导，待复核。** 三维最近邻铁磁余弦 XY，零外场全格自由态，单位复自旋 $z_x=e^{\mathrm i\theta_x}$。采用[单键单位](../current/start.md)，记
$$
   G(x-y)=\langle z_x\bar z_y\rangle,\quad g(l)=G(le_0),\qquad
   N(l)=-\langle j_0(0)j_0(le_0)\rangle,\quad
   U(l)=\langle j_1(0)j_1(le_0)\rangle .
$$
以下使用**过格点**的镜面，读该层前后的两条键各一半。主要结论是只要有[非零全格距磁场极限](../../../ising-to-o-n/work/xy-cft/normalization.md)，在 $\beta=\beta_\chi$ 就有
$$
       \boxed{\qquad
              \inf_{l\ \text{充分大}}l^4\min\{N(l),U(l)\}>0 .
                    \qquad}                                         \tag{1}
$$
无需假设流方差有界、内半径的对数不集中、分离流核收敛或流已有局域代表。也不使用共形反演。下文另给只在当前格距检查的充分条件。关键是同一条触面迹在横向相隔的两处被同时访问时，两处至少有一处的流不能全由其正对的端口送达。

## 一步不等式

设 $H=\{x_0=0\}$，$\theta$ 表示关于 $H$ 的反射，$x=(x_0,x_\perp)$。取 $0<c<C$ 固定，$R$ 为大整数，权 $f_x\ge0$、$\sum f_x=1$，支在
$$
       -C R\le x_0\le-cR,\qquad |x_\perp|_\infty\le C R .
$$
定义三个**磁**读数
$$
 \begin{aligned}
     P_R&=\sum_x f_x G(x-\theta x),\\
     Q_R&=\sum_{x,y} f_x f_y
             \langle z_x z_y\bar z_{\theta x}\bar z_{\theta y}\rangle,\\
     E_R(\delta)&=\sum_{|x_\perp-y_\perp|_\infty\le2\delta R}
                  f_x f_y\left[G(x-\theta x)G(y-\theta y)
                                +2G(x-y)G(x-\theta y)\right].
 \end{aligned}
$$
下标 $\theta x$ 指镜像格点，$\theta_x$ 是自旋角。$Q_R$ 中镜面左右两枚同号腿使用**同一对位置的镜像**。$E_R$ 直接包括 $x=y$ 和所有投影相近的点对。常数只随 $c,C$ 及模型上端变化。取 $0<\delta<\min(c,1)/8$，$\delta R$ 充分大，$\ell=\lfloor c_* \delta R\rfloor$，其中 $c_*>0$ 是固定小常数。则在 $0<\beta\le\beta_\chi$ 有
$$
 \boxed{\quad
              P_R\le \sqrt{Q_R+E_R(\delta)}
                       + C_*\delta R^2 g(\ell)\sqrt{N(\ell)} .
        \quad}                                                       \tag{2}
$$
尤其若 $Q_R\le(1-\kappa)P_R^2$ 且 $E_R(\delta)\le\kappa P_R^2/2$，$0<\kappa\le1$，则
$$
           R^4 N(\ell)\ge c'\kappa^2\delta^{-2}
                                  \left(\frac{P_R}{g(\ell)}\right)^2 .
                                                                         \tag{3}
$$
这两式也允许逐半径调温。式 (2) 中的小距离 $\ell$ 是证明所用的真实半径，未用单调性把下界反向传到较远处。

## 共同触面迹与端口

先在关于 $H$ 对称的有限自由盒中工作。引用[镜面触面迹的共同实现](../../../ising-to-o-n/work/sector/residue/fold-moment.md#共同实现)，说明具体需要的三个恒等式。把左右半图折叠，在内部将差方向的进出口配对，镜面不配。两端都在面上且内部不再遇面的开迹记为 $p\in\mathcal P$。在各内部格点对配对段及一个额外空位作均匀单纯形分配，$L_p(x)$ 为属于 $p$ 的各段权之和，$\Lambda_x=\sum_p L_p(x)$。令 $m_p(u)$ 是迹 $p$ 在投影点 $u\in\mathbb Z^2$ 的端数，重合时计两次。对于有内部访问的 $p$，$\sum_u m_p(u)=2$。有
$$
 \begin{aligned}
    \mathbb E\Lambda_x&=G(x-\theta x),\\
    \mathbb E\sum_{p\ne p'}L_p(x)L_{p'}(y)
          &=\langle z_x z_y\bar z_{\theta x}\bar z_{\theta y}\rangle,\\
    \mathbb E\Lambda_x\Lambda_y&\le G(x-\theta x)G(y-\theta y)
                                         +2G(x-y)G(x-\theta y).
 \end{aligned}                                                       \tag{4}
$$
前两式即[镜像矩 (1)](../../../ising-to-o-n/work/sector/residue/fold-moment.md#任意阶镜面读数)在一、二阶，适用于重复格点。切开外标后两对腿全到达镜面当且仅当所在触面迹不同。第三式是[保留误差的双访上界 (7)–(8)](../../../ising-to-o-n/work/sector/residue/fold-moment.md#保留误差的双访上界)。其中负四阶累积量、平方余项与未访问参数所付的误差均有号，直接舍掉即可。这一步保留了跨镜面的长边，短边 $G(x-y)$ **只出现一次**。

写 $e_-(u)=((-1,u),(0,u))$，$e_+(u)=((0,u),(1,u))$。另有[端口等式 (14)](../../../ising-to-o-n/work/sector/residue/fold-moment.md#近面层的通量与访问)
$$
 \begin{aligned}
     F_x(u)&=\tfrac12\left\langle
          \big(j_{e_-(u)}+j_{e_+(u)}\big)
                       \sin(\theta_{\theta x}-\theta_x)\right\rangle\\
           &=\tfrac12\mathbb E\sum_p L_p(x)m_p(u)\ge0,
       \qquad \sum_u F_x(u)=G(x-\theta x).
 \end{aligned}                                                       \tag{5}
$$
所引公式中正弦与过面键角差的方向均与这里相反，乘积相同。等式也可由镜面开迹反向得到，未标开迹两端方向相反，标记所在迹切开后给两枚同向端口。

## 先删远端口的标记，再取平方

保留一处访问 $(x,p)$ 当且仅当它的**两个**端口都满足 $|u-x_\perp|_\infty\le\delta R$。写 $L_p^0(x)$ 为保留后的权，令
$$
               M=\sum_x f_x\sum_p L_p^0(x).
$$
若不保留，至少有一个端口在外，故 (5) 给
$$
       P_R-\mathbb E M
          \le 2\sum_x f_x
                    \sum_{|u-x_\perp|_\infty>\delta R}F_x(u).
                                                                         \tag{6}
$$
若 $(x,p)$ 与 $(y,p)$ 都保留，则其投影相距至多 $2\delta R$。不同迹的贡献直接用 (4) 第二式，同迹只需对投影近带用 (4) 第三式。于是
$$
         (\mathbb E M)^2\le\mathbb E M^2\le Q_R+E_R(\delta).          \tag{7}
$$
这样只用远端口损失的**一阶**平均，不需要 $\Lambda$ 的高阶一致可积性。也不需要比较一张面与另一张面各自的折叠测度。

## 用一对磁点的 Ward 估计远端口

给定 $x$，取 $0\le\chi\le1$ 为以 $x_\perp$ 为心的横向截断，在心处等于一，支在半径 $\delta R$ 内，单步差至多 $C/(\delta R)$。在时间方向取 $b(s)$，于 $-\lceil(C+2)R\rceil\le s\le-1$ 为一，$s=0$ 为 $1/2$，$s>0$ 为零，更左侧为零。对 $b(s)\chi(u)$ 作[格点角变分](../current/start.md#扭转响应与角流的区别)，两端的值分别为一和零，靠 $H$ 的两层贡献恰为 $\sum_u\chi(u)F_x(u)$。为使侧面有正距，取 $\chi$ 为两个一维光滑平顶窗的乘积，各自在坐标差不超过 $\delta R/2$ 时为一。其余项包括后盖及四片侧壁。

每个这样的键均可沿其法向放一张镜面，把它和两磁点正距隔开，镜面两侧所需空带至少 $c'\delta R$。由[反射正性与坐标压缩](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)，单键反射范数至多 $\sqrt{N(\ell)}$。磁端为两个点的正弦，其反射平方由四磁腿的[逐色 Wick 界](../../../ising-to-o-n/work/os/cluster.md)至多 $C g(\ell)^2$。选 $c_*$ 足够小兼顾取整。后盖边权绝对和为 $O(\delta^2 R^2)$，四片侧壁为 $O(\delta R^2)$，故
$$
       0\le G(x-\theta x)-\sum_u\chi(u)F_x(u)
                      \le C\delta R^2 g(\ell)\sqrt{N(\ell)}.         \tag{8}
$$
这里左侧是全格读数。严格说，先在有限对称盒把 (6) 的外部和估成有限盒 $G(x-\theta x)-\sum_u\chi(u)F_x(u)$，代入 (7)。固定 $R$ 送盒耗尽，此时只涉及有限个局域矩。再在全格作 (8) 各个方向的反射，无须在同一个有限盒中拥有所有侧面的反射对称。合并即得 (2)，由 $1-\sqrt{1-\kappa/2}\ge\kappa/4$ 得 (3)。

## 近投影与同点的代价

若 $f_x\le B R^{-3}$ 且某个 $1<\rho<3$ 满足
$$
              g(l)\le B g(R)\big(R/(1+l)\big)^\rho
                           \qquad(0\le l\le C'R),                    \tag{9}
$$
$C'$ 取到容纳支撑及其镜像，$g(0)=1$，则
$$
                        E_R(\delta)\le C_B g(R)^2\delta^{3-\rho}.
                                                                         \tag{10}
$$
事实上各跨面磁二点都至多 $C_B g(R)$。由坐标压缩，$E_R(\delta)$ 至多
$$
         C_B R^{-3} g(R)^2
             \sum_{|v|_\infty\le C'R,\ |v_\perp|_\infty\le2\delta R}
                       \left(\frac R{1+|v|_\infty}\right)^\rho.
$$
半径 $2\delta R$ 内按三维求和，外面按每层 $O((\delta R)^2)$ 个点求和，因 $\rho>1$ 得 (10)。包括 $v=0$ 的一项，因 $\rho<3$ 没有留下对角质量。不需要平方泡图。

即使没有向内固定幂，只要在所取列上有固定倍率的轴值比较，且
$$
 \lim_{\eta\downarrow0}\limsup_R
      \frac{\sum_{|v|_\infty\le\eta R}G(v)}{R^3 g(R)}=0 ,
                                                                         \tag{11}
$$
就有 $\lim_{\delta\downarrow0}\limsup_R E_R(\delta)/g(R)^2=0$。确实先切出半径 $\eta R$ 的小盒用 (11)，外面用 $g(\lfloor\eta R\rfloor)\lesssim_\eta g(R)$，只剩 $O_\eta(\delta^2)$。故任一无磁接触的可见列上，只须检验一窗有 $P_R\gtrsim g(R)$、$\limsup Q_R/P_R^2<1$，即可得到某个固定小比例距离的正下界。

## 全格距磁极限给出严格亏损

现在设 $\beta=\beta_\chi$，有非零全格距磁极限。按[归一化与标度](../../../ising-to-o-n/work/xy-cft/normalization.md#标度和指数)以及[二荷指数 (2)](../../../ising-to-o-n/work/xy-cft/pole/exponent.md#结论)，$1/2<\Delta<3/4$，且存在 $\alpha>0$。在固定分离紧集，$G(\lfloor Rz\rfloor)/g(R)\to |z|^{-2\Delta}$，四磁腿按 $g(R)^2$ 归一后也趋于相应连续分离核。故 $g$ 正规变化，取 $2\Delta<\rho<3$ 有 (9)，直接将二进倍数比迭代再用单调性即可。

以物理尺度的 $v=-e_0$ 为心，$f$ 取半径 $\epsilon<1/8$ 小球中均匀格点权。先固定 $\epsilon$。则 $P_R/g(R)$ 的极限有独立于 $\epsilon$ 的正下界。相应的 $Q_R/g(R)^2$ 有连续四点的平均极限。说明合点处理。在整个球上，$Q_R$ 的每个四点按[复 Wick](../../../ising-to-o-n/work/loop/overlap.md)只允许正负配对，全部跨面，故逐项至多 $C g(R)^2$，包括 $x=y$。两点相距小于 $\eta R$ 的部分按 $C_\epsilon\eta^3+o(1)$ 估计，余部用分离收敛，最后送 $\eta\downarrow0$。对连续平均用[两端强同号点裂 (1)](../../../ising-to-o-n/work/xy-cft/pole/strong.md#结论)，
$$
                         \limsup_{R\to\infty} Q_R/g(R)^2
                                             \le C\epsilon^{2\alpha}.
$$
确实固定球内的两点 $v+\epsilon a,v+\epsilon b$ 及各自镜像，同号端内部相距 $\epsilon|a-b|$。用各自的中点为团中心，形状均取两端距离一的有界点对，再以 $\epsilon|a-b|$ 为两端点裂尺度，文中的紧形状一致性给该上界。对角集合面积为零。

所以可先取一个固定小 $\epsilon$ 使 $Q_R\le P_R^2/2$ 对全部充分大 $R$ 成立。再选固定 $\delta>0$ 使 (10) 给 $E_R(\delta)\le P_R^2/4$。最后 (9) 确保 $P_R/g(\ell)$ 有统一正下界。(3) 遂给出 $R^4N(\lfloor c_*\delta R\rfloor)\ge c'>0$。对每个充分大目标整数 $l$，取 $R=\lceil l/(c_*\delta)\rceil$，则 $\lfloor c_*\delta R\rfloor=l$，故 $l^4N(l)$ 有统一正下界。[法向受切向控制](../../../ising-to-o-n/work/infrared/normal.md#转移空间上的恒等式)给 $l^4 U(l)$ 同样结论，证明 (1)。这里没有从全格距假设推出四次幂的反向上界。
