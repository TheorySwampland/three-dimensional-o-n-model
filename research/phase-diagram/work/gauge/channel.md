# 两个转子副本的连续边观测

研究推导，待复核。先取任意有限图上的零场 XY，固定非负边强表 $J$，每条边定向一次。令 $\mathbb T$ 表示单位复数，$b_e(u)=\bar u_i u_j$ 对 $e=i\to j$。复数也表示有两个实坐标的平面向量，点积是实内积。记 $\pi_J$ 为原自旋律。下述观测以[四元数的条件独立提升](../../../ising-to-o-n/work/infrared/sharpness/quaternion.md#双份提升)在圆周上的版本为终点，在到达终点前比较可见的信号和隐藏的铁磁耦合。

## 先取自旋再给记录

先取 $s\sim\pi_J$，独立取各点 $u_i$ 为 Haar 均匀，置 $v_i=u_i s_i$。给定两层，每条边独立读
$$
        Y_e(t)=t\big(b_e(u)+b_e(v)\big)+B_e(t),\qquad 0\le t\le J_e .
$$
$B_e$ 是两实坐标独立的标准 Brown 运动。对确定时间表 $0\le t_e\le J_e$，记已读记录的条件期望为 $\langle\ \rangle_t$。到每个 $t_e$ 的全段历史只需端点值。关于两层 Haar 乘积，条件密度正比于
$$
  \exp\sum_e\left[
    Y_e(t_e)\cdot(b_e(u)+b_e(v))+
          (J_e-t_e)b_e(u)\cdot b_e(v)\right].                         \tag{1}
$$
确实先验的边项为 $J_e b_e(u)\cdot b_e(v)$，记录似然的补偿为 $-t_e(1+b_e(u)\cdot b_e(v))$。特别在 $t=J$，给定记录两层独立同分布。

对于有限整数荷 $p$，令 $F_p(u)=\prod_i u_i^{p_i}$，
$G(p)=\pi_J(F_p)$，$m_p(t)=\langle F_p(u)\rangle_t$。则
$$
 \boxed{\qquad
    D_t(p):=\mathbb E|m_p(t)|^2
      \ \nearrow\ D_J(p)=G(p)
                  \qquad(t_e\ \text{逐个增加至 }J_e).
 \qquad}                                                             \tag{2}
$$
单调性是记录增多时的正交投影，终值由 $F_p(s)=\overline{F_p(u)}F_p(v)$ 得出。对任意有限多个 $p$，平均后 $\mathbb E[\overline{m_p(t)} m_q(t)]=0$ 当 $p\ne q$，因为可把两层同时逐点乘以任意固定的 $z$，相应地把每个 $Y_e$ 旋转 $b_e(z)$。故 (2) 也对任意可积平方的 Haar 测试给出对角分解，终值乘子为全部的 $G(p)$。

对于非零 $p$，$D_0(p)=0$。若在只含 $t_e>0$ 的子图上有一个分量的 $p$ 总和非零，则 $D_t(p)=0$，因为这个分量可以在不改变任何记录的情况下共转。反过来，各分量的 $p$ 总和均为零时，可选有限个带方向的观测边，使相应 $b_e$ 的乘积为 $F_p$。把同一边上的重复要求归为同方向，使用 $Y_e(t_e)$ 或其共轭的相应幂。给定两层，复圆高斯的同向矩只保留均值的幂。因此所得多项式与 $F_p(u)$ 的内积是一组非负的 $G(q)$ 的线性组合，其中 $G(0)$ 项严格正。故 $D_t(p)>0$。

## 每份记录上的剩余项

对单层有界复函数 $F$，写 $m_t(F)=\langle F(u)\rangle_t$，置
$$
       R_t(F)=\langle F(u)\overline{F(v)}\rangle_t-|m_t(F)|^2 .
$$
逐记录有
$$
           0\le R_t(F)\le
            \langle|F(u)|^2\rangle_t-|m_t(F)|^2.                     \tag{3}
$$
右侧由 Cauchy，左侧将 (1) 中的余耦合逐边展开成
$$
    \sum_{n\in\mathbb Z} I_{|n|}(J_e-t_e)
                                 b_e(u)^n\overline{b_e(v)^n}
$$
后对 $F-m_t(F)$ 计算得出。这给正半定双线性型，允许记录本身有任意相位。

令 $\Gamma_{t,e}(F)$ 为下列两个复数之列，
$$
 \Gamma_{t,e}(F)=
       \langle(F(u)-m_t(F))(b_e(u)+b_e(v))_{\mathbb R^2}\rangle_t .
$$
对任意预先选定、从 $t$ 逐坐标增加到 $J$ 的分段光滑路线，
$$
 \boxed{\qquad
      R_t(F)=\mathbb E\left[\left.
          \int_t^J\sum_e |\Gamma_{s,e}(F)|^2\,ds_e
                                     \ \right|\ Y(t)\right] .
 \qquad}                                                             \tag{4}
$$
这也给出 $G(p)-D_t(p)$ 的无条件公式。

证明 (4) 时沿路线读 Brown 增量，$m_s(F)$ 是有界鞅。给定 $Y$，微分 (1) 得 $Y_e$ 导数正是 $\Gamma_{s,e}$，故两实坐标的二次变差之和为式中被积量。可以直接对平滑的归一化有限积分用 Itô 公式，原噪声的互变差为零，任何漂移不改变二次变差。终值的条件二阶矩为 $\langle F(u)\overline{F(v)}\rangle_t$，由末端条件独立及塔式法则得到。这就给出 (4)。

## 割的代价

对单个 $p$ 和实格点函数 $a$，$d_e a=a_j-a_i$，逐记录有
$$
      \mathrm i\left(\sum_i p_i a_i\right)m_p(t)=
                \sum_e(d_e a)\,Y_e(t_e)^\perp\cdot\Gamma_{t,e}(F_p).
                                                                         \tag{5}
$$
这是对两层同时转过角表 $v a$，在 $v=0$ 对记录的相应旋转求导。令 $\mathcal R_{Y(t)}(p)$ 是以 $|Y_e(t_e)|^2$ 为电导输送散度 $p$ 所需的最小能量。于是
$$
       \sum_e |\Gamma_{t,e}(F_p)|^2
                   \ge \mathcal R_{Y(t)}(p)|m_p(t)|^2.                \tag{6}
$$
在没有可行流时，(2) 之后的条件给 $m_p(t)=0$，此处右侧取零。其余情形只须对 (5) 用 Cauchy，再对 $a$ 优化。

## 逐边擦除的上界

给定 $s\sim\pi_J$，以条件独立的方式开边，开边概率为
$$
          p_e(s)=1-\exp\big(-t_e|1+b_e(s)|^2\big) .
$$
记 $\mathcal O_p$ 表示开图的每个分量都具有零总荷。则
$$
                   D_t(p)\le\mathbb E_{\pi_J}\Pr_s(\mathcal O_p).
                                                                         \tag{7}
$$
证明时先把 $s$ 额外披露，条件均值的平方范数只增不减。此时 $u$ 仍是独立 Haar 先验，每条边独立观测 $b_e(u)$，漂移乘了固定复系数 $1+b_e(s)$。

给定其余任意记录，只比较一条边的信息。写 $W=c b_e(u)$，$c=1+b_e(s)$，以 $Z$ 表示给定其余记录和 $b_e(u)$ 后 $F_p(u)$ 的条件均值。噪声单独抽取，所以改为观测 $W$ 的带噪值时，预测 $F_p$ 等于预测 $Z$。在时刻 $v$ 对 $Z$ 的剩余均方误差记为 $a(v)$。由与 (4) 相同的鞅二次变差计算，
$$
    -a'(v)=\mathbb E\big|\operatorname{Cov}
            (Z,W_{\mathbb R^2}\mid\text{已读})\big|^2
                     \le |c|^2 a(v).
$$
因此 $a(t_e)\ge e^{-|c|^2t_e} a(0)$。若改成以 $p_e(s)$ 的概率完整读出 $b_e(u)$，其余情形不读，所剩误差对 $Z$ 恰为右侧。故此替换不会降低条件均值的平均平方。

逐边替换。最后完整读出的相位差在每个开分量内确定所有 $u$ 到共同转角，且各分量的剩余转角独立均匀。因此所读条件均值的模平方为 $\mathbf1_{\mathcal O_p}$，得到 (7)。

在三维最近邻图上，$t_e\le a$ 且 $5(1-e^{-4a})<1$ 时，普通二点荷由自避路求和得到
$$
       D_t(\delta_y-\delta_x)\le C_a \left[5(1-e^{-4a})\right]^{d(x,y)}.
$$
这里 $d$ 为图距离，$a=0$ 时只看不同点。该估计无需 $J$ 是高温，含有序相中的弱观测。

## 与温度的区别

在任意三维偶周期盒中取齐次 $J_e=\beta$，(2) 给出
$$
         \chi_L(\beta)=
            \sum_{y}\mathbb E
                   |\langle\bar u_0 u_y\rangle_{J}|^2 .
$$
(4) 则给出沿观测路径逐步增加这一右侧的方式。即使 $\chi_L$ 发散，足够小的共同观测时间下该和仍由 (7) 一致有界。但观测时间只在 (1) 内变动，底层角差律仍按最初的 $\beta$ 抽取。这里的非负导数不能直接当成增大原耦合的导数。
