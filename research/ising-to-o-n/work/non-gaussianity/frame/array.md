# 在移动的空带后同时恢复每根普通磁行的平方和

**研究推导，待复核。** 取三维最近邻零场单位球面、$N=3,4$，[偶周期磁化率端点](../../continuity/endpoint.md)及原温度的周期热力学极限。不用 W。考虑[同一张表上的真实前缀](../arrival/monitor.md#同一张振幅表)，记 $\Pi$ 为旧桥的未归一测度，$q$ 为当前的平方半径。每个 $s$ 在 $|x_1|\le C s$ 内预定边长至多 $C s$ 的格盒 $D_s$。用 $V_q(x,y)=\langle z_x\bar z_y\rangle_q$，实部和虚部均含实际半径，初图记 $V$。沿用[普通增长](../twoplane/regular.md#结论)的 $g_s=V(0,se_1)$。取 $R=2^n$，对二进 $s\le R$ 只要求
$$
      \sum_{x\in Q_s} V(0,x)\lesssim s^3g_s,\qquad
            g_u\lesssim (s/u)^{1+\delta}g_s\quad(u\ge s)
                \quad (0<\delta<1).
$$
记 $\mu_s$ 为 $s^{-3}$ 倍计数，$K=V/g_s,\ K_q=V_q/g_s$。给定 $m,\theta>0$ 和充分大固定 $A$，除去 $\Pi$ 质量 $O_m(R^{-m})$ 的事件，至多 $\theta n$ 个所选尺度失效。每一有效尺度在满足 $q=1$ 于 $x_1>-As$ 的所有读取时刻都有
$$
    \boxed{\qquad
       \sup_{x\in D_s}
            \|K_q(x,\cdot)-K(x,\cdot)\|_{L^2(D_s,\mu_s)}
                          \lesssim_{m,\theta} A^{-(1+\delta)/2}.
          \qquad}                                                     \tag{1}
$$
归一化以后原核行的二阶范数可以无界，(1) 只计差。

## 一次付出整张表的二阶范数

在[外界面反射](../fock/hinge.md#模板及带内条件)的记号下，取任意有限个实模板 $F_j$ 及非负确定性中心 $c_j$。允许依最左端振幅为每一份选平移，带内中心化代价分别为该页 (1) 的 $K_j'$。对两种方向分别令
$$
       D=\left(\sum_j w_j \max_y
             [\varepsilon(H_{j,y}-c_j)]_+^2\right)^{1/2},
       \qquad H_{j,y}=\mathbb E[F_{j,y}\mid a_{S_s}]
$$
其中 $w_j\ge0$。上侧 $\varepsilon=1$ 取主动块的角表，下侧 $\varepsilon=-1$ 取被动平面角表，三分量时后一种用[以单轴读旧路](../larger/wall.md#把二维块留给测试)。两种情形 $\varepsilon H_{j,y}$ 关于被动振幅 $a_{S_s}$ 递减。限于该页模板所需的单调性，原图均值不必为一。

置 $h=-As$，取支撑于 $S_s$ 中 $x_1\le4h$ 的非负递减振幅函数 $u$，有
$$
   \|\Pi_h(uD)\|_2
         \le\left(\sum_j w_j(K_j')^2\right)^{1/2}\|\Pi_{4h}u\|_2 .
                                                                    \tag{2}
$$
这里 $\Pi_l$ 投到第 $l$ 层的全部真自旋。确实，如[反射 (2)](../fock/hinge.md#在同一侧付两份偏差)，取 $\Theta$ 关于 $h$ 层反射，左边的平方至多 $\mathbb E[u\,\Theta u\,D^2]$。为每个 $j$ 选 $y_j$ 实现最大，置 $v_j=u[\varepsilon(H_{j,y_j}-c_j)]_+$。
条件于 $a_{S_s}$ 时，$\Theta u$ 与 $\varepsilon F_{j,y_j}$ 的角均值同向单调，故条件 FKG 给
$$
 \begin{aligned}
   \mathbb E[u\,\Theta u\,D^2]
       &\le\sum_j w_j\mathbb E[v_j\varepsilon(F_{j,y_j}-c_j)\Theta u]\\
       &\le\|\Pi_{4h}u\|_2\sum_j w_j K_j'\|\Pi_h v_j\|_2 .
 \end{aligned}
$$
按向量范数的条件 Jensen 不等式，
$\sum_j w_j\|\Pi_h v_j\|_2^2\le\|\Pi_h(uD)\|_2^2$。用 Cauchy 即得 (2)。

对当前余图直接以 $\langle F_{j,y}\rangle_q$ 取代 $H_{j,y}$ 定义 $D_q$。由[外侧条件比较](../arrival/scout.md#只在外面保留被动块的振幅)及凸性，$D_q\le\rho_q(D)$。因 $D$ 仍递减，[首次越过时去掉一项](../arrival/monitor.md#首次越过时去掉一项)和[隔两级的反射迭代](../fock/hinge.md#多个尺度及大门槛)原样适用。故除了所述例外，所有允许时刻都有
$$
                 D_q\le C_{m,\theta}\left(\sum_jw_j(K_j')^2\right)^{1/2}.
                                                                    \tag{3}
$$
实际可先把右侧的范数换成任一正的上界，零值时取极限。有限盒内的振幅及读取次数截断同所引页。

## 把一枚真点平移到整行

给定 $|j|_\infty\le 2Cs$，取 $F_j=\Re(z_0\bar z_j)/g_s$，$c_j=K(0,j)>0$，整组平移到 $x$。有
$$
            K_j'\le C\big(\sqrt{c_j A^{-1-\delta}}+A^{-1-\delta}\big).
                                                                    \tag{4}
$$
确实，先对固定位置做带内插入，留出 $As/4$ 以上空层。用[空背景的实根估计](../larger/spectral.md#根的平均值及几何平均)，令原对除以 $c_j$，每腿用 $(c_jg_s)^{-1/2}$。该证明对一对真点完全适用。具体说，沿带轴反射共轭重复 $k$ 次，异带响应每行和至多 $e=C A^{-1-\delta}/c_j$，由空隙及轴值上界。每带自身响应是一。两端振幅多项式留下的行和在固定 $s,A$ 时有界。实根参数的算术平均至多 $1+C e+o(1)$，几何平均下极限至少一，后者只用交替反射下界及[两端振幅正关联 (4)](../larger/spectral.md#两个端点的振幅多项式)。故所引页 (5) 的界为空背景下的 $C\sqrt{e(1+e)}$，未假定 $e$ 很小。乘回 $c_j$，再按[读左端后平移](grid.md#从固定插入到看过一侧再选平移)使用剩余空层，得 (4)。对所有固定 $s$ 的谱极限先送 $k$，与改进最终尺度的上界不交换。

现在在 (3) 取 $w_j=s^{-3}$，因 $\sum_j w_j c_j\lesssim 1$，两种符号各分一半例外，便得 (1)。事实上还可将关于 $x$ 的上确界放进对相对位移 $j$ 的平方和内。
