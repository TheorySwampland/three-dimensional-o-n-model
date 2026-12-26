# 双副本增压中分出中间频段

**研究推导，待复核。** 取[双副本增压 (2)](repeat.md#三维中两个独立副本)的三维周期立方体及同样条件，$F,F'$ 独立同律，齐次场压强满足 $P_F(v)\le C|v|^r$，$6/5\le r<2$。则
$$
     \boxed{\qquad
      \lim_L V^{-1}\log\mathbb E e^{t F\cdot F'}
                          \le C_r t^{4r/(2+r)}\qquad(0<t\le1).
       \qquad}                                                      \tag{1}
$$
此处 $4r/(2+r)\ge3/2$，当 $r>6/5$ 时严格。关键是只对较高频率的两份读数都用高斯上界。对中间频段，第一份仍用高斯上界，第二份读数改用齐次场压强。

## 线性化中保留方差

设 $S$ 为实半正定矩阵，$\max_i S_{ii}\le d$，$\|S\|\le H$，$v>0$。则
$$
       V^{-1}\log\mu_L e^{v^2(F,SF)}
           \le C\big[(v^2 d)^{r/2}
                      +(v^2 H)^{r/(2-r)}\big]+o_L(1).               \tag{2}
$$
先取独立的标准实高斯表 $g$。按[齐次场的棋盘估计](repeat.md#三维中两个独立副本)，左边至多为
$$
       V^{-1}\log\mathbb E_g \exp\left[
          C v^r\sum_i|(S^{1/2}g)_i|^r\right]+o_L(1).
$$
令 $D(g)=V^{-1/r}\|S^{1/2}g\|_r$，则 $\mathbb E_g D\le C\sqrt d$，且 $D$ 关于欧氏距离的 Lipschitz 常数至多 $\sqrt{H/V}$。由标准高斯 Lipschitz 集中，
$$
               \Pr(D>C\sqrt d+z)\le e^{-Vz^2/(2H)} .
$$
用 $C v^r z^r\le z^2/(4H)+C'(v^2H)^{r/(2-r)}$ 及尾积分就得 (2)。零矩阵直接成立。

## 三段

取 $\alpha=(4-2r)/(2+r)\le1/2$。按格 Laplace 特征值平方根分成
$$
       [0,C_0\sqrt t),\quad[C_0\sqrt t,C_0t^\alpha),\quad
                  [C_0 t^\alpha,\infty),
$$
投影分别记作 $Q,P,J$，$C_0$ 是充分大的固定常数。用 Hölder 分开三段，系数的固定倍乘均纳入常数。

* 高频 $J$ 按[双副本原证明](repeat.md#三维中两个独立副本)对两份读数都用高斯上界，得到 $C t^{2-\alpha}+o_L(1)$，因 $J(-\Delta)^{-1}J$ 的平方迹除以体积至多 $Ct^{-\alpha}$。
* 中频 $P$ 先对 $F'$ 用高斯上界，得到 $\mu_L e^{C t^2(F,SF)}$，$S=P(-\Delta)^{-1}P$。按壳求和，$d\le Ct^\alpha$，$H\le C/t$。由 (2)，每点费用是 $C[t^{r(1+\alpha/2)}+t^{r/(2-r)}]+o_L(1)$。
* 低频 $Q$ 用 $2 F'\cdot QF\le (F,QF)+(F',QF')$。这次 (2) 取 $S=Q$，$v^2=Ct$，$d\le C(t^{3/2}+V^{-1})$，$H=1$，得到 $C[t^{5r/4}+t^{r/(2-r)}]+o_L(1)$。

因 $2-\alpha=r(1+\alpha/2)=4r/(2+r)$，而 $5r/4$ 和 $r/(2-r)$ 都不小于这个数，得到 (1)。

## 四次谐波和单向代价

三维最近邻模型中，$N\ge4$，$m_*=0$。对任意 $104/5<Q<24$，取 $r=Q/(Q-4)$，由[整倍复制 (1) 与四次谐波的分解](repeat.md#四次谐波)及 (1)，
$$
            P_{\Re z^4}(t)\le C_Q |t|^{4Q/(3Q-8)} .
$$
故相对熵密度上限 $d\le1$ 下的平均读数绝对值上限至多为 $C_Q d^{1/4+2/Q}$。在 $N\ge5$ 时用于[偏移平面间的单向距离](cost.md#结论)，该文 (3) 的第二项指数可换成 $1/4+2/Q$。于是该文末段的 $\eta$ 换成
$$
            \eta=\frac1{12}+\frac{10}{3Q}
                                 \ \longrightarrow\ \frac{19}{78}.
$$
取同样的实场强度 $h=t^{2/(1+20\eta/19)}$，得到
$$
         \boxed{\qquad
              \limsup_V d_t\le C_\kappa t^\kappa
                                \qquad(\kappa<20/49).
             \qquad}                                                \tag{3}
$$
这里仍是固定两平面外部记录后，两张半径仅对下降部分取均方的代价。还需将它用于真实的角配分比较。
