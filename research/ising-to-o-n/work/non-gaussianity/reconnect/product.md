# 普通二点与一访矩阵的逐项积

**研究推导，待复核。** 先取任意有限零场铁磁单位球面图，$2\le N\le4$，写 $z_x=s_x^1+\mathrm i s_x^2$，
$$
   G_{ij}=\langle z_i\bar z_j\rangle,\qquad
   H_{ij}(o)=\langle z_o^2\bar z_i\bar z_j\rangle.
$$
同点异号标签也保留其模长。取固定根 $o$，以下用实对称核
$$
                      L_o(i,j)=G_{ij}H_{ij}(o).
$$

## 有限图上的结论

有
$$
                    \boxed{\qquad L_o\succeq0.\qquad}              \tag{1}
$$
同样允许每点各自有确定的非负半径。特别是 $i,j,o$ 可以任意重合。该式在磁化率端点的局部弱极限上仍成立。它与[一访矩阵](../traceaxis/active.md#一访的矩阵)的半正定亏损方向不同，两者可同时使用。下文将用它证明二荷在两个相距任意远的尺度之间的下界。

取两份独立自旋 $s,t$。第一份带 $H_{ij}(o)$ 的标签，第二份带 $G_{ij}$ 的标签。各自分成前两轴和余下 $N-2$ 轴，在前两轴上的长度记为 $r_x,q_x$。以下先在两份**先验**下给定各点 $\{r_x,q_x\}$ 的无序对，平均这两份长度的分配和两块的全部角变量。边作用仍放在积分中，最后再除配分平方。

用[两个圆平面的计算](../../infrared/plane-pair.md#每块的计算)。具体地，写 $r_x=u_x+\epsilon_x v_x,\ q_x=u_x-\epsilon_x v_x$，其中 $u_x\ge v_x\ge0$ 固定，$\epsilon_x$ 是独立等概正负号。相等时也可加上这个符号。第一块两角依次取 $\phi_x-\psi_x,\phi_x+\psi_x$，$\phi,\psi$ 是两份独立均匀角，满同态保持乘积 Haar 测度。以 $\phi_{xy}=\phi_x-\phi_y$ 等记角差，两份第一块的边点积和等于
$$
  2(u_xu_y+\epsilon_x\epsilon_y v_xv_y)
                 \cos\phi_{xy}\cos\psi_{xy}
 +2(\epsilon_x v_xu_y+\epsilon_y v_yu_x)
                 \sin\phi_{xy}\sin\psi_{xy}.
$$
特别是正弦项的系数中两个符号具有相同的正号。铁磁边指数逐次展开后，第一块的每一项都是
$$
                  c\,\epsilon^A R(\phi)R(\psi),\qquad c\ge0,
$$
其中 $R$ 为实的正余弦乘积，$\epsilon^A$ 是符号的单项式。

对于任意实列 $f$，两份的标签乘积按 $f_i f_j$ 求和后是
$$
  \begin{aligned}
   &r_o^2\sum_{i,j} f_i r_i q_i\, f_j r_j q_j
     \exp\{\mathrm i[(2\phi_o-2\phi_j)-(2\psi_o-2\psi_i)]\}\\
   &\qquad = (u_o+\epsilon_o v_o)^2 F(\phi)\overline{F(\psi)},\\
   &F(\phi)=\sum_j f_j (u_j^2-v_j^2)\exp\{2\mathrm i(\phi_o-\phi_j)\}.
  \end{aligned}
$$
关键是 $F$ 不再含分配符号，$r_o^2$ 则是 $\epsilon_o$ 的非负系数多项式。因此加入第一块的任一展开项后，角积分给 $|\int R(\phi)F(\phi)\,d\phi|^2$，其余关于 $\epsilon$ 的系数均非负。

余块将两份的次序交换。每点相应长度依次为 $u'_x+\epsilon_x v'_x,\ u'_x-\epsilon_x v'_x$，有 $u'_x\ge v'_x\ge0$，这是因为两份的总长度相同。二维余块使用同样的双角计算，$F$ 取常数一，故角积分后仍有非负系数。零维时直接略去。一维时把两份带符号的余坐标记为 $a_x,b_x$，令 $U_x=a_x+b_x,\ V_x=a_x-b_x$。每条边的余块作用只用 $(U_xU_y+V_xV_y)/2$。独立对称符号使 $(U_x,V_x)$ 等概为
$$
       \pm 2(u'_x,\epsilon_x v'_x),\qquad
       \pm 2(\epsilon_x v'_x,u'_x).
$$
故每点的任意幂次平均也是 $\epsilon_x$ 的非负系数多项式。最后对全部 $\epsilon_x$ 平均，每个符号单项式给零或一，得到 (1)。所有展开在有限图上绝对收敛。

## 任意两尺度的二荷下界

取三维最近邻 $N=3,4$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态工作，先取热力学极限。记 $G(x)=G_{0x}$，
$$
          g_l=G(le_1),\quad b_l^2=H_{le_1,le_1}(0),\quad
             X_l=\sum_{x\in Q_l}G(x),
          \qquad Q_l=[-l,l]^3\cap\mathbb Z^3 .
$$
固定 $3/2<\rho<3$ 和 $C_0,C_1<\infty$。设 $r\le s$ 是充分大的二进半径，满足
$$
           b_l\le C_0(r/l)^\rho b_r\quad(1\le l\le r),
                  \qquad X_s\le C_1 s^3g_s .                       \tag{2}
$$
只需要**内端宽二荷纪录**和**外端普通磁比较**。则
$$
   \boxed{\qquad
              b_s\gtrsim b_r\left(\frac{g_s}{g_r}\right)^2,
       \qquad
       \frac{b_s/g_s}{b_r/g_r}\gtrsim \frac rs\,\frac{s g_s}{r g_r}.
     \qquad}                                                       \tag{3}
$$
常数仅依赖固定模型及 (2) 的参数。不需要 W、牛顿二点、外端二荷纪录或振幅比的下界。中间尺度没有条件。外端若为[递减磁振幅](../arrival/radial.md#结论)的 $\nabla M_j/M_j$ 充分小处，$s=2^j$，则 $s g_s\asymp M_j$ 且 $X_s\lesssim s^2 M_j$，正好有 (2) 第二项。

为证 (3)，先由[轴值和与盒内和 (6)](../../large-charge/tensorhardy.md#轴值和与盒内和)及单调性得 $g_{\lfloor s/C\rfloor}\lesssim_C g_s$ 于任一固定 $C>1$。由[跨空带的微分](../../continuity/prediction.md#跨空带的微分)，轴点 $s e_1$ 的 $s/8$ 邻域内一阶格差至多 $C g_s/s$。确实沿第一坐标留出正比 $s$ 的转移间隙，时间或横移格差的乘子与间隙合计至多 $C/s$，两端反射范数各至多 $C\sqrt{g_s}$。于是存在 $\delta\in(0,1/16)$ 固定，使
$$
                G(w)\asymp g_s\qquad (w\in s e_1+Q_{2\delta s}).
$$
取 $W$ 为 $s e_1+Q_{\delta s}$ 上的均匀概率。对 $w,w'$ 在该小盒中，关于面 $x_1=s/2$ 反射 Cauchy，
$$
                    H_{ww'}(0)\lesssim b_s g_s .
$$
因为 $z_0^2$ 的反射范数为 $b_s$，$z_w z_{w'}$ 反射平方中各跨面普通二点至多 $C g_s$，用[四标签比较](../../large-charge/labelexchange.md#三角不等式)即可。又 $G(W,W)\lesssim X_s/s^3\lesssim g_s$，故
$$
                         L_0(W,W)\lesssim b_s g_s^2.                \tag{4}
$$

对内端取[普通增长 (2)](../twoplane/regular.md#结论)给出的固定厚壳 $S_r$，令 $p$ 为壳上的均匀概率。该页 (1)–(3) 给
$$
  H_{pp}(0)\asymp b_r g_r,\quad
     \sup_{i,j\in S_r} H_{ij}(0)\lesssim b_r g_r,\quad
       G(0,p)\lesssim g_r,\quad G(p,p)\lesssim g_r .
$$
这里 $H_{pp}(0)=\sum_{ij}p_i p_j H_{ij}(0)$。逐点上界用 (3) 的 $B(d)\lesssim b_r$ 于 $d\asymp r$，若 $d>r$ 再用轴向单调；盒和放大固定倍数也只需同一单调性。因此
$$
                          L_0(p,p)\lesssim b_r g_r^2.               \tag{5}
$$

最后，对任意两个非零非负窗 $u,v$，有
$$
  \frac{H_{uv}(0)}{2G(0,u)G(0,v)}
      \ \ge\ \frac12\frac{H_{uu}(0)}{2G(0,u)^2}.                    \tag{6}
$$
事实上[一访矩阵 (1)](../traceaxis/active.md#一访的矩阵)把左边写为 $1-\langle h_u,h_v\rangle$，其中 $\|h_u\|,\|h_v\|\le1$。所以它至少是 $(1-\|h_u\|^2)/2$。这一步对一切固定有限分量成立。

取 $s/r$ 充分大，使 $S_r\subset Q_{\delta s}$。由上面的小盒比较，$G(i,w)\gtrsim g_s$ 于 $i\in S_r,\ w\in\operatorname{supp} W$。取 $u=p,v=W$，由 (6) 有 $H_{pW}(0)\gtrsim b_r g_s$。所以
$$
       b_r g_s^2\lesssim L_0(p,W)
                    \le \sqrt{L_0(p,p)L_0(W,W)}
                    \lesssim\sqrt{b_r b_s}\ g_r g_s .
$$
中间一步是 (1)；两端用逐项非负及 (4)、(5)。整理即为 (3)。余下的有界倍率 $s/r$ 由[宽纪录处固定倍率比较 (6)](../twoplane/envelope.md#二荷纪录处的普通轴值)直接得到。

## 分量数的限制

任意 $N\ge5$ 时，可以先给定前四轴以外的全部真实自旋，剩余是固定半径的四分量图。因此条件矩的逐项积再取平均仍半正定。但 (4)、(5) 中使用的是**无条件矩相乘**，不能直接把两份平均交换。若要用同一双角证明 (1)，一个充分条件为余块维数 $d=N-2$ 的无场球面配分，在每点交换两份给定长度以后，乘积关于全部交换符号的 Fourier 系数均非负。上面只核对了 $d=0,1,2$。
