# 用反射核替掉混色响应上界中的内部协方差

**研究推导，待复核。** 采用[单轴相位](phase.md#记号)的三维最近邻零场单位球面模型、任意固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$ 原温度周期热力学极限、W 及 $3/2<\rho<2$ 宽纪录的共同分离子列。以下在固定纵轴的 Walsh 偶指标中计算。对任一严格正侧点 $x$，把[混色响应](phase.md#两个实参数)的正测度上界减去同侧高斯创新。这样即使把另一枚磁腿向 $x$ 靠拢，所用的两个一阶读数都只需要反射距离的代价。

## 结论

用 $X,Y,D,T,d,m,Q$ 的记号。即 $X,Y$ 为实轴磁单位，$D=((s_x^e)^2-(s_x^j)^2)/b_R,\ T=2s_x^e s_x^j/b_R$，$d=\nu D,\ m=\nu Y_x,\ Q=d+\alpha m^2/2$。记
$$
     B(f,g)=G(f,\vartheta g),\qquad C=G-B,\qquad
             h=B(x,x),\quad k=K(x-\vartheta x).
$$
$f,g$ 可取紧支于开正侧的光滑磁窗，先避开 $x$。定义
$$
    M_f=\nu X_f X_x-C(f,x),\qquad
    R_f=\nu X_f T-\alpha C(f,x)m,\qquad m_f=\nu Y_f .
$$
则在任一共同分布聚点，对 $f\ge0$ 有
$$
       \boxed{\qquad
         M_f\ge0,\qquad |R_f-\alpha m M_f|
                            \le \sqrt{2\alpha Q}\, M_f .
              \qquad}                                                \tag{1}
$$
左边的差正是原来的 $\Delta_f$。此外
$$
 \boxed{\begin{aligned}
   \lim\mathbb E M_f&=B(f,x),\\
   \lim\mathbb E M_f M_g&=h B(f,g)+2B(f,x) B(g,x),\\
   \lim\mathbb E R_f R_g&=\tfrac k2 B(f,g)+2\alpha^2 h B(f,x)B(g,x).
 \end{aligned}}                                                       \tag{2}
$$
(2) 是格点内积的极限。这些式子允许把 $f$ 换成任一严格正侧单点 $z$。包括 $z=x$ 时的含义为先取格距极限再合点。每一处的反射宽度正，故这一步由 (2) 的二阶连续性定义。没有使用格点上 $X_x^2$ 的原始读数来代替合点极限。

## 横向混合项

需要下式，按柱宽、格距的次序在二阶范数下成立，
$$
                    \nu(D Y_f)=d m_f-\alpha C(f,x)m+o(1).
                                                                    \tag{3}
$$
先令 $f$ 位于零面与 $x$ 之间的开带。在 $f$ 与 $x$ 之间另取时间 $s$。在 $s$ 面读
$$
      Z_s=\nu_s D+\tfrac\alpha2
                    \big((\nu_s Y_x)^2-G(x-\vartheta_s x)\big).
$$
按[留轴的带内消去](../blocktilt/reservoir.md#在带内消掉横向平方)，$Z_s$ 满足[带内磁创新 (1)](../frame/strip.md#命题)的反射系数假设，且在零面预测有固定高矩。故该处 (3) 给
$$
                         \nu[Z_s Y_f]=(\nu Z_s)m_f+o(1).
$$
给定零面时，$\nu_s Y_x$ 和 $Y_f$ 在极限为联合高斯，均值分别为 $m,m_f$，条件协方差为 $C(f,x)$。这是[有序平面磁预测](../positive/mirror.md#有序平面之间的增量)包含带内磁窗的版本。协方差也可由在 $s$ 面撤回预测后直接计算。点预测用光滑窗逼近，误差按所引留轴证明在任意固定阶范数趋零。于是 $(\nu_s Y_x)^2$ 与 $Y_f$ 的条件协方差为 $2m C(f,x)+o(1)$。撤去 $D$ 的中间预测就得 (3)。

以下把 (3) 推到开正侧其它位置。写 $V_f=\nu(D Y_f)$，$J_f=\nu(T X_f)$。由[混色磁链](../duplicate/mixed.md#混色的分离极限)，用 $\simeq$ 表示两边之差趋零，有
$$
 \begin{aligned}
      \mathbb E V_f V_g,\ \mathbb E J_f J_g
        &\simeq \tfrac k2 B(f,g)
            +\alpha^2 h\,[G(f,x)G(g,x)+B(f,x)B(g,x)],\\
      -\mathbb E V_f m,\ \mathbb E J_f m
        &\simeq \alpha h G(f,x).
 \end{aligned}                                                       \tag{4}
$$
确实两张表都是纵轴偶表，内积直接反射。纯二荷对给首项。剩余项中 $D$ 用 $\alpha({:X^2:}-{:Y^2:})/2$，$T$ 用 $\alpha XY$。两根磁腿接向不同的二荷，各有同侧或交叉接法，余下的一对相接给 $h$。另一行只有同侧腿接本端二荷。普通磁窗碰撞用[相位式的去碰撞](phase.md#反射预测)。

故 $V_f+\alpha G(f,x)m$ 的极限二阶范数受 $C_x B(f,f)^{1/2}$ 控制。$d m_f+\alpha B(f,x)m$ 也有同一界，由单点预测四阶矩及 $m_f$ 的高斯四阶矩即得。由[两端预测的联合逼近 (5)](../frame/strip.md#两端预测的联合逼近)，前述带内实窗按 $B$ 范数已经稠密。因此带内的 (3) 传递到任意所述 $f$。这里逼近窗可有号，所有逐格点计算都先在固定窗上进行。

## 移动相位

令 $Z=X+\mathrm iY$。在单组二荷卫星中另乘
$$
                         1+\mathrm i t(Z_f-\mathrm i m_f)
$$
取 $t$ 实。此因子对每份零面记录都允许。事实上它的常数为 $1+t m_f$，非零时提出常数后余下系数仍是纯虚数，等于零时用连续性。$f\ge0$ 保证是锥方向，故[相位的实根性及卫星替换](phase.md#保留两个相位)仍成立。含 $m_f$ 的项在共同极限中由紧性传递。

由横向条件高斯律，
$$
 \begin{aligned}
    \nu[(Z_f-\mathrm i m_f) Z_x]
          &=\nu X_f X_x-\nu(Y_f Y_x)+m_fm=M_f,\\
    \nu[(Z_f-\mathrm i m_f)(D+\mathrm i T)]
          &=\mathrm i\big[J_f+V_f-m_fd\big]=\mathrm i R_f .
 \end{aligned}
$$
以上两式写的是聚点值，第二行用了 (3)。以 $u$ 为实卫星参数，极限二次式为
$$
                    d-tR_f-\sqrt2\alpha u(m+tM_f)-\alpha u^2 .
$$
其判别式给 $Q-t(R_f-\alpha m M_f)+t^2\alpha M_f^2/2\ge0$。对有理 $t$ 同时取限，再用[磁响应 (1)](even.md#逐点的一阶响应)给出的 $M_f\ge0$，得到 (1)。

最后 (2) 的首两行来自[偶指标磁表 (3)](even.md#扣除确定协方差)，末行由 (4) 代入 $R_f$。任意分离点可先用小概率窗逼近，因反射范数只读取固定间距的点核，误差在格距后趋零。合点时在 (2) 中对两个逼近窗作差，右侧由 $B$ 的连续性趋零，得到所称延拓。
