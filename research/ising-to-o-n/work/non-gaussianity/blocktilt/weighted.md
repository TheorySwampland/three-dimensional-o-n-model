# 余张量重加权下的整盒磁预测

**研究推导，待复核。** 取[微小近场](probe.md)的三维最近邻铁磁球面、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$、W、可积二荷纪录与共同子列。热力学极限先取。$G$ 为任意正 Yukawa 混合，允许质量谱总数无穷。$\alpha$ 和 $E$ 采用[独立余张量](../frequency/residual.md#等式)的规范。以下给出[单侧预测](../onset/reflection.md#一项可观测的差)在一座小目标盒上的版本，代价随盒半径趋零。

## 结论

给定三根正交实单位向量 $a,c,n$。记
$$
      T=aa^\top-nn^\top,\qquad U=aa^\top-cc^\top .
$$
取宏观半径 $r$ 的立方盒 $B$，中心 $z$，记
$$
       \mathcal F_B=\sigma\{E_V(f):
                    f\in C_c^\infty(B^\circ),\
                    V^\top=V,\ \operatorname{tr}V=0,\ Vn=0\}.
$$
则在 $z,y$ 取自两份有正距的固定紧区、$r$ 充分小时，
$$
        \boxed{\qquad
                 \mathbb E[E_T(y)\mid\mathcal F_B]\le C r
                                   \quad\text{几乎处处}.
             \qquad}                                                \tag{1}
$$
点端在配对后取平滑极限。常数可依赖两区和 $G$，与 $r$ 及条件测试无关。特别是对 $f\in C_c^\infty(B^\circ)$，$w$ 为支在根的紧区内的非负光滑概率窗，置
$$
        A=E_U(f),\qquad L=E_T(w).
$$
则
$$
          \boxed{\qquad
           (\mathbb E L A)^2
                 \le C r\left(C r\,\mathbb E A^2-\mathbb E L A^2\right).
             \qquad}                                                \tag{2}
$$
此式直接用 (1) 测 $(b+A)^2$，对 $b\in\mathbb R$ 优化即可。$A$ 只涉及与 $n$ 正交的轴，允许这一测试，且各次固定窗都有高矩。这个判别式将在[有限总质量的结论](finite.md)中使用。

## 不读一根符号轴

先在有限图上。$B_R=RB\cap\mathbb Z^3$。给定 $0\le F_R\le C_0$，只读 $B_R$ 上各点向 $n^\perp$ 的投影，特别允许读 $|n\cdot s_i|$。记 $m_R=\mathbb E[X_R(y_R)\mid s_{B_R}]$，$X_R=\sqrt{2/g_R}\,s$。则
$$
 \limsup_R\limsup_{\rm vol}
      \mathbb E F_R\left[T:D_R(y_R)-\frac\alpha2(a\cdot m_R)^2\right]
                          \le0,\quad
           D_R(i)=(s_i s_i^\top-I/N)/b_R .                          \tag{3}
$$

确实，在[近场选择横向](probe.md#借近场指定横向)中以 $c$ 作近场的轴，取该页的 $v_R=a$，选出给定目标后与倾斜磁预测正交的 $u_R$。倾斜只在目标外，且与 $n$ 正交。给定目标后的不接任何场腿的单色根路径质量记为 $U_{t,B}^\circ/N$。由[实向量场比较](../../continuity/real-wick.md#被标记的一条路)，再用 $n$ 的符号展开，
$$
  \langle F_R (u_R\cdot s_{y_R})^2\rangle_t
      \le \langle F_R U_{t,B}^\circ/N\rangle_t
      \le \langle F_R(n\cdot s_{y_R})^2\rangle_t .
$$
末步和[留下一根符号轴](../onset/reflection.md#留下一根符号轴)相同。先在全图固定 $n^\perp$ 投影，剩下的符号是零场铁磁 Ising 图。展开 $n$ 方向的边，在 $B_R$ 外均匀配对，保留根的两腿在进入 $B_R$ 前相接的部分。它在积分其余分量后正是中间项。无需 $u_R$ 本身不读符号，也无需 $B_R$ 是分面。将上述两端同乘场配分，消去标量并除以 $b_R$。代入[近场的磁平移 (3)](probe.md#局域强度和磁平移)，$n$ 项没有平移，$u_R$ 项按该文末节以 $-(u_R\cdot m_R)^2$ 下界平方差。送 $t\to\infty$ 时 $u_R\to a$ 依概率，给出 (3)。误差使用 $F_R$ 的固定上界，结论中系数不依赖它。

## 用加权范数作六次反射

给定任一非负有界 $\mathcal F_B$ 测试 $F$，先取有限表的连续函数。用局部张量窗减去相应的局部磁平滑平方窗，按[余项的格点实现](../positive/mirror.md#张量余项的条件独立)构造 $F_R$，使其和所需的磁窗、张量窗及真面预测联合收敛。支撑与 $B$ 的边界保持间隙，平滑半径可充分慢地趋零，且无须读出任何 $n$ 符号。设 $\mathbb E F>0$，用 $F_R/\mathbb E F_R$ 加权，记相应期望为 $\mathbb E_* $。以下证明
$$
       \limsup_R\limsup_{\rm vol}\mathbb E_* (a\cdot m_R)^2
                                  \le C r .                         \tag{4}
$$
因为权只用 $B_R$，给定整盒的预测 $m_R$ 在加权后不变。

取中心 $z$、半径 $2r$ 的同心盒。对它的每一外半空间 $H$，用 $\Pi$ 表其界面的格点逼近。设 $Y_R$ 是 $H$ 内正距的有限个 $a$ 轴磁点端的实线性组合。对任何整盒 $B_R$ 可测实读数 $V_R$，$\mathbb E_* V_R^2\le1$，有
$$
       |\mathbb E_* V_R Y_R|^2
           \le \mathbb E_* \big[\mathbb E[Y_R\mid s_\Pi]^2\big]
            \ \longrightarrow\
              \sum_{i,j} b_i b_j G(y_i-\vartheta y_j) .             \tag{5}
$$
这里 $Y_R$ 的系数为 $b_i$，位置趋于 $y_i$，$\vartheta$ 关于该界面反射。左边不等式用的是未加权真面预测，因 $F_R V_R$ 一起在该面的另一侧。收敛用[独立于反侧余张量的磁预测](../onset/reflection.md#一项可观测的差)及[真面条件独立 (4)–(5)](../positive/mirror.md#张量余项的条件独立)。具体地，有限组磁预测与全部反侧余张量窗联合取限，预测是高斯且同这些余项独立，点端按跨面平方平滑后取极限。预测的平方一致可积，因为高斯极限的二阶矩就是镜像二点，格点二阶矩收敛到该值。故加权分子在极限中只多乘 $\mathbb E F$，恰与分母约去。可以先对每个外半空间取可数稠密的一批点端。固定 $R$ 时在有限盒给定的读数及真面预测按[热力学更换](../positive/gain.md#一点的两种预测)取限。

于是[逐质量能量](energy.md#从六个外半空间得到同一族函数)的证明可用于
$$
                   u(x)=\lim_R\mathbb E_* V_R\, a\cdot X_R(x_R).
$$
该证明只需 (5)，不要求加权后的格点律本身反射正。得到同一盒外的分解 $u=\int u_q d\nu(q)$，六份半空间中的梯度能量之和及六份 $L^6$ 范数平方之和，在 $d\nu(q)$ 下的积分均有绝对上界。取在两倍盒附近为一、支在四倍盒内的截断 $\chi$，$|\nabla\chi|\lesssim1/r$。代入该页的 Green 公式，得
$$
     |u(y)|\le C\big(\|\nabla\chi\|_2+\|\nabla\chi\|_{6/5}\big)
                       \le C'\sqrt r .
$$
所用 $G_q(x-y)$ 及其梯度的正距上界都在 $d\nu(q)$ 下平方可积。取 $V_R$ 为按加权二阶范数规范的 $a\cdot m_R$，得 (4)。这里没有出现 $C_0/\mathbb E F$ 的损失。

把 (4) 代入 (3)。左侧的张量先在固定分面上反射平滑，乘 $F_R$ 取极限，因 $F$ 与磁场独立，磁 Wick 平方的配对为零。因此 $\mathbb E[F E_T(y)]\le C r\,\mathbb E F$。点预测的二阶收敛由余项的跨面反射平方给出。用有界逼近传给全部 $\mathcal F_B$ 事件即得 (1)。

同一论证也可对[薄柱](energy.md#结论)直接保留该页 (1) 中的常数。给定柱内部的紧支测试，(5) 可用柱面本身，无须先取两倍盒。这里没有推广到任意含 $n$ 符号的权，也没有先对带权模型假定影响随距离减弱的格点估计。
