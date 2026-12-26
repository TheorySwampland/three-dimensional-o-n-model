# 在首次响应损失的位置上积分阈值

**研究推导，待复核。** 取三维最近邻自由 XY，零场，$\beta_\chi$。用全格复二点 $G(x)=\langle z_0\bar z_x\rangle$，$Q_R$ 是最大范数闭格盒，$N=R^3$，$X_R=\sum_{Q_R}G$，$a=X_R/N$。假定在所取半径上有常数 $\eta>0$ 和 $C<\infty$ 使
$$
                X_l/X_R\le C(l/R)^{3/2+\eta}
                         \qquad(1\le l\le R).
$$
取 $p>2$ 使 $p(3/2-\eta)<3$，则
$$
               \sum_{u\in Q_{2R}}G(u)^p\lesssim_p N a^p              \tag{1}
$$
由轴上界及二进求和成立。取 $f=(N\sqrt a)^{-1}\mathbf1_{Q_R}$。记 $M=Z_f=\sum f_x z_x$。在充分大的有限自由盒中写
$$
      V=\langle|M|^2\rangle\asymp1,\qquad
      d=V^2-\tfrac12\langle|M|^4\rangle .
$$
盒的充分大门槛可依赖 $R$，以下各常数与耗尽盒无关。取平方半径 $q_i\in[0,1]$，在耦合 $\sqrt{q_iq_j}J_{ij}$ 的图中令 $z_i=\sqrt{q_i}\exp(\mathrm i\theta_i)$，写
$$
 F_{ij}(q)=\langle z_i\bar z_j\rangle_q,\qquad
 m_i(q)=F_{if}(q),\qquad m_i=m_i(\mathbf1).
$$
设 $\mu_{fg}$ 为普通桥，质量 $F_{fg}(\mathbf1)$，$q^*$ 为读完该桥后剩余的平方半径。

## 结论

对一个充分大的固定 $L$，
$$
 \boxed{\qquad
        d^{p-2}\sum_{y\in Q_{LR}}
          \int \frac{m_y(q^*)^3}{(q_y^*)^2}\,d\mu_{fy}
                    \gtrsim_p 1 .
            \qquad}                                                \tag{2}
$$
从而只需证明该和在某列上一致有界，即可在同一列取得固定的四阶亏损。这里的三次方是**同一份余图的响应之积**，尚未以真四荷替代。以下沿用[首个响应停时](../../non-gaussianity/competition/stop.md)，但只读一条普通桥。

## 沿步列的两个非负微分

写 $\partial_y=\partial_{q_y}$。当 $q_i>0$ 时，对任意 $x,y$，
$$
   0\le \partial_y m_x(q)\le
      C\,\frac{m_y(q) F_{yx}(q)}{q_y^2} .                            \tag{3}
$$
为证此式，可逐个测试 $F_{xb}(q)$。非负性来自 Ginibre。外腿的导数若非零就是右侧同型界，因为 $F_{yy}(q)=q_y$。对相接边 $yi$ 微分，去掉两点的乘积项后用复 Wick，得
$$
 \partial_y F_{xb}(q)\Big|_{\text{边}}
     \le\frac1{4 q_y}\sum_{i\sim y}J_{yi}
                (F_{xy}F_{bi}+F_{xi}F_{by}).
$$
在当前图有 $\sum_i J_{yi} F_{bi}\lesssim F_{by}/q_y$。确实[双迹单访](../../switch/background.md)给
$F_{by}\ge F_{bi} F_{iy}/q_i$，单边下界给 $F_{iy}\gtrsim J_{yi}q_i q_y$，度数有界即可求和。这就证明 (3)。

沿一条 $ff$ 桥按实际时间读，当前点为 $y=I_t$，$q=q(t)$。有 $dq_y=-dt$，其它分量不变，全部分量几乎必然严格正。用 $B_x=\partial_y m_x(q)$，$B=\partial_y F_{ff}(q)$，则
$$
   B=\frac1{N\sqrt a}\sum_{x\in Q_R}B_x,\qquad
              \int d\mu_{ff}\int B\,dt=d .                         \tag{4}
$$
后式直接用[同图的第二条桥](../../non-gaussianity/competition/capacity.md#高斯反设下的稀疏集合)读 $F_{ff}(q^*)$。

## 逆响应比的行界

令 $D=Q_{\lfloor R/2\rfloor}$，$m_x\asymp\sqrt a$ 在 $D$ 成立。定义随路径及时间改变的
$$
  A=\{x\in D:m_x(q)\ge m_x/4\},\qquad
           u_x=F_{yx}(q)/m_y(q).
$$
逐张图都有
$$
                    \sum_{x\in A}u_x^p\lesssim_p N a^{p/2}.         \tag{5}
$$
事实上任取支于 $A$ 的非负表 $h$ 及 $z\in A$，由 $F(q)\le G$ 和 (1)，
$$
       F_{zh}(q)\lesssim N^{1/p}\sqrt a\,\|h\|_{p/(p-1)}m_z(q).
$$
由[二点势极大值 (2)](../../embedding/transfer.md#二点势的极大值估计)这条界乘四后在 $y$ 仍成立，把 $\sqrt q$ 逐点吸入 $h,f$ 即可。作正锥对偶得到 (5)，不用保证 $y\in A$。

## 一次阈值积分

以 $\tau_{x,\theta}$ 表示 $m_x(q)$ 第一次降至 $\theta m_x$ 的时刻，令 $\sigma$ 是首次离开 $Q_{LR}$ 的时刻，未达者取 $\infty$。由[同一停时换端 (3)](../../non-gaussianity/competition/stop.md#连续时间与改换终点)，对 $x\in D$，
$$
 \begin{aligned}
   \int d\mu_{ff}\int_{t<\sigma}
             \mathbf1_{\{m_x/4\le m_x(q)\le m_x/2\}}u_x B_x\,dt
      &=m_x\int_{1/4}^{1/2}
                   \mu_{fx}\{\tau_{x,\theta}<\sigma\}\,d\theta \\
      &\gtrsim m_x^2 .                                               \tag{6}
 \end{aligned}
$$
首式由连续不增函数的换元公式，平坦段不贡献。第二式先去掉离盒的路，按[六面反射](../../non-gaussianity/mirror/window.md#穿过窗口与绕开窗口)及滑动红外，耗尽盒充分大时每枚 $fx$ 腿的损失至多 $C\sqrt a/L$。再舍掉 $m_x(q^*)>m_x/4$ 的路，由[同汇点换端](../recurrent/stopping.md#剩余响应与后半路)，
$$
   \int m_x(q^*)\,d\mu_{fx}=\tfrac12\langle z_x^2\bar M^2\rangle
                          =o(m_x^2)
$$
在 $x$ 一致。末式例如用[同号幂降](cone.md)，至少一枚腿距 $x$ 小于 $\sqrt R$ 的项按普通配对至多 $C a X_{\lceil\sqrt R\rceil}/X_R=o(a)$，其余直接有负幂。于是可先固定 $L$ 充分大，再取 $R$ 充分大。

令 $v=(m_y(q)/q_y)^2$。由 (3) 有 $B_x\lesssim v u_x$，所以
$$
                u_x B_x\lesssim
           (v u_x^p)^{1/(p-1)} B_x^{(p-2)/(p-1)} .
$$
对 (6) 求和，右侧用 Hölder、(4) 和 (5)，得到
$$
 \begin{aligned}
          N a &\lesssim
          \left(N a^{p/2}\int d\mu_{ff}\int_{t<\sigma}v\,dt\right)^{1/(p-1)}
                         (N\sqrt a\,d)^{(p-2)/(p-1)} .
 \end{aligned}
$$
把 $t<\sigma$ 放宽至 $I_t\in Q_{LR}$。在一次停留里面的 $t$ 处切开，前段为一根 $f\to y$ 普通桥，末表正是 $q$，后段总权 $m_y(q)$。见[任意时刻切开](../../os/vector/suffix.md#在任意时刻切开)，有限图上两段在 $y$ 的停留相加，体积元的 Jacobian 为一。因此放宽后的 $v$ 积分等于 (2) 的和，约去 $N a$ 的幂即证。

若仅有二次行和及其平方尾紧，也可用 (5) 的对偶证明，在整个桥上先把 $u_x\ge K\sqrt a$ 的项取出。由 $\sum_A u_x^2\lesssim N a$，这样的集合体积至多 $C N/K^2$。重做 (5) 只对这个集合取测试，给 $\sum_{x\in A,\,u_x\ge K\sqrt a}u_x^2\le\epsilon_K N a$，其中 $\epsilon_K\to0$ 来自 (1) 的平方尾紧版本。对其余项用 $u_x B_x\le K\sqrt a B_x$。若仍有 $X_{\lceil\sqrt R\rceil}=o(X_R)$，就得到
$$
      1\lesssim Kd+\epsilon_K\sum_{y\in Q_{LR}}
          \int \frac{m_y(q^*)^3}{(q_y^*)^2}\,d\mu_{fy}.
$$
这里的平方尾紧只需对 $G^2$ 在 $Q_{2R}$ 中体积 $o(N)$ 的任意小集，要求其和为 $o(Na^2)$。
