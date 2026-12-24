# 任意两弱端的桥与近乎定长的磁窗

**有限图推导，待复核。** 有限零场铁磁 XY 图列，初始实际平方半径 $a$ 任意。记 $z_i=\sqrt{a_i}e^{\mathrm i\theta_i}$，$G_{ij}=\langle z_i\bar z_j\rangle$，$V(f,h)=f^{\mathsf T}G h$。所有窗非负。设 $F$ 只满足
$$
                V(F,F)\to1,\qquad \langle|z_F|^4\rangle\to1.        \tag{1}
$$
这里不需先选定检测势或估计二荷矩。

## 结论

可以只按初图和 $F$ 选出一份删点窗 $f=F\mathbf1_R$，满足
$$
                      V(F-f,F)\to0 .
$$
对**任意**两弱端 $w,w'$ 置
$$
                  p=V(w,f),\qquad p'=V(w',f),
                  \qquad g=V(w,w').
$$
有 $g\gtrsim p p'$。更重要的是，对任意固定 $C<\infty$，图列中从充分大处起，
$$
    \boxed{\quad
         g\le C p p'
         \ \Longrightarrow\
        \mu^a_{w,w'}\{\gamma:V_{a-T^\gamma}(F,F)\le 1-c_C\}
                                             \ge c_C g .
          \quad}                                                     \tag{2}
$$
$c_C>0$ 只需依赖 $C$。$\mu$ 是[实际时间普通桥](../traceaxis/active.md#普通链的绝对时间)，$T^\gamma$ 是全桥的逐点实际时间。两个弱端可在看到 $R$ 以后选择，允许 $p,p'$ 无下界。也可按两端取格点混合，只要上界在混合后成立。

换言之，若两弱端普通二点按经过该磁窗的两个普通响应之积计费，则原桥有固定概率使余图的这个自配有固定损失。这给出[大平方格胞](rare.md#结论)与贯穿桥的一项直接冲突条件。它需要上侧的二点比较，且其中的窗先做了删点。若在未筛选桥上尚未取得该比较，不能直接以 (2) 排除稀少历史。

## 先做一次普通行修剪

由[普通核的绝对误差 (2)](loss.md#一张普通核的绝对误差)，取 $U=F$ 及 $p_i=V(i,F)$，有
$$
                  \sum_{ij} F_i F_j |G_{ij}-p_i p_j|\to0 .
$$
所引证明在这里仅用 (1)。确实加场 $s\Re z_F$ 后，角度 Ginibre 给 $G^s_{ij}\ge G_{ij}$ 和 $G^s_{ij}\ge m_i^s m_j^s$，其中 $m_i^s=\langle z_i\rangle_s$。由 $|z_F|\to1$ 及角平均，对每个固定 $s$，$\sum F_i F_j(G^s_{ij}-G_{ij})\to0$，$\sum F_i|m_i^s-c_1(s)p_i|\to0$，且 $c_1(s)\to1$ 当 $s\to\infty$。这先控制负部，正部由总和给出。

选趋零够慢的 $\eta>0$，令
$$
           R=\left\{i:p_i>0,\,
                 \sum_j F_j|G_{ij}-p_i p_j|\le\eta p_i\right\},
               \qquad \pi_i=f_i p_i .
$$
于是 $\sum\pi_i\to1,\ V(F-f,F)\to0$。为省常数，下文在选 $R$ 后将 $f$ 除以 $\sqrt{V(f,f)}=1+o(1)$，$\pi_i,p,p'$ 用新 $f$，$p_i$ 不变。此时 $V(f,f)=1$，由 (1) 和正展开仍有 $\langle|z_f|^4\rangle\to1$。记 $P_i^q(h)=V_q(i,h)$，上标 $q$ 表实际平方半径逐点缩小到 $q\le a$。用 $\pi(S)=\sum_{i\in S}\pi_i$。在初图对一切 $i\in R$ 及 $S\subset R$ 有
$$
                |P_i^a(f\mathbf1_S)/p_i-\pi(S)|\le 2\eta .         \tag{3}
$$

### 两个行估计

任取 $q\le a$。在 $q$ 的[双副本开迹](row.md#双副本给终端集的限制)上从 $x$ 到 $y$，其中 $x,y$ 可以是窗。将访问点 $i\in S$ 的指示乘 $q_i f_i/p_i$，$q_i$ 是实际平方半径。以 $x_i=V_q(x,i),\ y_i=V_q(y,i)$ 暂记两响应。对未归一的一访和二访用 Cauchy 得
$$
       \left(\sum_{i\in S} f_i x_i y_i/p_i\right)^2
           \le4 V_q(x,y)
              \sum_{i,j\in S} f_i f_j
                         \frac{x_i G^q_{ij} y_j}{p_i p_j}.           \tag{4}
$$
$S$ 总是 $R$ 的子集；零半径点的项取零。访问指示只用于这一代数式。

若 $R'\subset R$ 满足 $\pi(R')\ge3/4$，并且 (3) 对 $i\in R'$ 和 $S\subset R'$ 在 $q$ 图上成立，允许把误差 $2\eta$ 换成 $\epsilon_0$，则对任意 $x$ 及 $S\subset R'$ 有
$$
 \begin{aligned}
      & V_q(x,f\mathbf1_S)
         \le C_1(\pi(S)+\epsilon_0)V_q(x,f\mathbf1_{R'}),\\
      & V_q(x,f\mathbf1_S)
         \ge c_1(\pi(S)-\epsilon_0)_+^2 V_q(x,f\mathbf1_{R'}).
 \end{aligned}                                                        \tag{5}
$$
取 $\epsilon_0$ 小的固定绝对常数即可。第一式在 (4) 取 $y=f\mathbf1_{R'}$，第二式将 (4) 的求和范围改为 $R'$ 并取 $y=f\mathbf1_S$。右边均用 $y_j/p_j\le2$，再对 $j$ 求和。

特别在同一条件下有
$$
                   V_q(x,y)\ge c_2 V_q(x,f\mathbf1_{R'})
                                         V_q(y,f\mathbf1_{R'}).     \tag{6}
$$
记右边两因子为 $X,Y$，只需看 $XY>0$。在 $R'$ 上令 $s_i=x_i/(X p_i),\ t_i=y_i/(Y p_i)$。两者按 $\pi$ 积分均为一。由 (5) 第二式，各自低于一个足够小的固定数的集合均有 $\pi$ 质量小于 $1/10$。过高的部分直接用积分也可分别舍去至多 $1/10$。在剩余集合 $S$，$s_i,t_i$ 都在固定正区间内。故 (4) 的左边至少 $c X^2Y^2$，右侧至多
$$
                   C_2 V_q(x,y) X Y V_q(f,f).
$$
因 $V_q(f,f)\le1$，得 (6)。初图取 $R'=R$，这也给出 $g\gtrsim p p'$。

另记
$$
                  A(q)=V_q(f,f),\qquad \Delta(q)=1-A(q).
$$
若 $\Delta(q)\le e$，在 $R$ 内删去 $P_i^a(f)-P_i^q(f)>\sqrt e\,p_i$ 的点，余集记 $R_q$。因角度 Ginibre 保证核逐项不增，
$$
        \pi(R\setminus R_q)\le\sqrt e,\qquad
        |P_i^q(f\mathbf1_S)/p_i-\pi(S)|\le2\eta+\sqrt e
                          \quad(i\in R_q,\ S\subset R_q).             \tag{7}
$$
故 $e$ 充分小时可用 (5)–(6)。

## 三种配对的损失

对四窗 $x,y,h,k$ 定义
$$
 \begin{aligned}
       D_q(xy;hk)
          &=V_q(x,y)V_q(h,k)-\|\Pi^q_{xy,hk}\|\\
          &=\int[V_q(h,k)-V_{q-T^\gamma}(h,k)]\,d\mu^q_{x,y}.
 \end{aligned}
$$
$\Pi$ 表两条配对指定、共享半径、只用一次真空配分的普通桥。故 $D_q\ge0$，且可互换两条桥。在初图省略下标。还有
$$
             D_q(xh;ff)\le V_q(x,f)V_q(h,f) .                      \tag{8}
$$
确实角度 Ginibre 给
$\langle z_x\bar z_h |z_f|^2\rangle_q\ge V_q(x,h) V_q(f,f)$，左侧的两种配对中一种为 $\Pi^q_{xh,ff}$，另一种 $\Pi^q_{xf,hf}$ 的质量至多是 (8) 右边。

对三个配对 $P=xy|hk,\ Q=xh|yk,\ S=xk|yh$，用 $K_P=V(x,y)V(h,k)$，$D_P=D(xy;hk)$，另两项同理。有
$$
             \boxed{\quad D_Q^2\le C_3 D_P(K_P+K_Q+K_S).\quad}       \tag{9}
$$
先看四个格点，用[双副本定向式 (3)](../../switch/identity.md#四个外腿)的正泛函 $[\cdot]$ 和三个非负的配对权 $W_P,W_Q,W_S$。这里的 $D_P$ 是该页实色量的四倍，因为本页每条普通桥质量按点积计。于是
$$
             D_P=2[W_QW_S],\qquad K_P\ge [W_P^2]
$$
以及轮换式。由[定向数的平方三角](../../walsh/cone.md#平方三角)，$W_Q\ge\min(W_P,W_S)/3$。因此逐图
$$
         (W_P W_S)^2\le 3 W_QW_S\,(W_P^2+W_S^2).
$$
用 Cauchy 即得 (9)。各标签可乘入实际半径，重合仍按标签区分。把 (9) 开根后对非负端窗求和，再用 Cauchy 即得窗版。

## 至少一个方向能降低自配

取 $p p'>0$，且 $g\le C p p'$。有
$$
          \max\left\{\frac{D(wf;ff)}p,\,
                       \frac{D(w'f;ff)}{p'}\right\}\ge c_3(C)>0 .
                                                                    \tag{10}
$$
否则可取两项均趋零的图列。对归一的 $w$ 到 $f$ 的普通桥，读完的图 $q$ 满足 $A(q)\to1$ 依概率，因第一项正是 $\Delta(q)$ 的平均。对任意固定正整数 $k$，
$$
                     M_k(q)=\langle |z_f|^{2k}\rangle_q
                               \ \longrightarrow 1
$$
在此概率下也成立。下界用 $A(q)^k$，上界用角度 Ginibre 的 $M_k(a)\to1$，后者由 $|z_f|\to1$ 依概率和普通磁窗高阶矩界得到。对 $w'$ 同理。

在初图另开 $k$ 条同窗 $f$ 到 $f$ 的指定普通桥，按它们**共同**的测度归一，记扣完后的图为 $q$。共同质量为 $M_k(a)/k!$。先读这批桥或先读另加的 $w$ 到 $f$ 的桥，有
$$
        \mathbb E V_q(w,f)
           =\frac{\int M_k(a-T^\gamma)\,d\mu^a_{w,f}(\gamma)}{M_k(a)}
           =(1-o(1))p .
$$
因此 $V_q(w,f)/p,\ V_q(w',f)/p'$ 同时依概率趋一。另一方面再加一条同窗桥给出
$$
                \mathbb E A(q)=\frac{M_{k+1}(a)}{(k+1)M_k(a)}
                                     \longrightarrow\frac1{k+1}.
                                                                    \tag{11}
$$

像 (6) 的证明，在初图可取 $\pi$ 质量至少 $1/2$ 的集合 $S$，对 $i\in S$ 有 $V(w,i)\asymp p p_i,\ V(w',i)\asymp p' p_i$。因 $G^q\le G$ 逐点成立，以上两弱端对 $f$ 的总响应只损失 $o(1)$ 的比例，就可在 $S$ 再舍去 $\pi$ 质量 $o(1)$，使两项下界在 $q$ 仍保留一半。这一陈述在概率趋一的事件上成立，余集可以依赖 $q$。在余集上应用 (4)，与 (6) 同样得到
$$
                 c\, p^2 p'^2\le C_4 V_q(w,w')\,p p' A(q)
                                  \le C_4 C p^2 p'^2 A(q).
$$
所以 $A(q)$ 以趋一的概率有正底，该正底不依赖 $k$。取 $k$ 足够大，与 (11) 矛盾。这证明 (10)。只开一条同窗桥时，(11) 给出的均值是 $1/2$，这里需要可以任取固定多条。

## 在全桥上读损失

仍取 $g\le C p p'$。若
$$
                         D(ww';ff)=o(p p'),                         \tag{12}
$$
则 (9) 给
$$
          D(wf;w'f)=o(p p').
$$
按 (10) 交换两端并取子列，可设 $D(wf;ff)\ge d p$，其中 $d>0$ 固定。下文按 $p$ 归一先读 $w$ 到 $f$ 的普通桥。以 $q_t$ 记前缀在真实时间 $t$ 后的图，$x_t$ 为活动点，$L$ 为桥长。由两式得到
$$
       \mathbb E\Delta(q_L)\ge d,\qquad
                  \mathbb E[1-V_{q_L}(w',f)/p']=o(1).              \tag{13}
$$
两个损失沿每条路都连续不减。因此第二式也同时控制全体前缀。

### 换终点以前的随机积分

写 $\Delta_t=\Delta(q_t)$，令
$$
       J_t=\frac{D_{q_t}(x_t f;ff)}{P_{x_t}^{q_t}(f)}
            =\mathbb E[\Delta_L-\Delta_t\mid\mathcal F_t],
                                     \qquad t<L .
$$
这里 $\mathcal F_t$ 不读真实终点，用[普通桥的径向续接](../replica/radial.md#向前消耗一段停留)。分母为零的状态在此桥上无质量。对任一 $0<e<d/2$，
$$
 \begin{aligned}
        \mathbb E\int_0^L\mathbf1_{\Delta_t\le e} J_t\,d\Delta_t
           &=\mathbb E\int_0^{\Delta_L\wedge e}(\Delta_L-r)\,dr\\
           &\ge e\,\mathbb E(\Delta_L-e)_+\ge e d/2 .
 \end{aligned}                                                       \tag{14}
$$
等式可把 $\Delta_t$ 换作时钟，对每个 $r$ 用首次到达该损失的停时。也可直接在停留段内用 $d\Delta_t=\partial_{q(x_t)}V_{q_t}(f,f)\,dt$ 和条件期望。

在 $\Delta_t\le e$，$V_{q_t}(w',f)\ge 3p'/4$ 的前缀上用 (7)。由**初图**的 (5) 第一式及 $G^{q_t}\le G$，
$$
              V_{q_t}(w',f\mathbf1_{R_{q_t}})\ge p'/2
$$
只需 $e$ 充分小，随后图充分大。另一方面，对 $q=q_t$ 和 $x=x_t$，将 $D_q(xf;ff)$ 中的第一个 $f$ 分成 $R_q$ 和其余部分。后一部分由 (8) 至多为
$$
           P_x^q(f) V_q(f\mathbf1_{R\setminus R_q}, f)
                                  \le 2\sqrt e\,P_x^q(f).
$$
前一部分至多 $P_x^q(f\mathbf1_{R_q})$。故 (6) 给
$$
     V_{q_t}(x_t,w')\ge c\,p' P_{x_t}^{q_t}(f)
                                          (J_t-2\sqrt e)_+.        \tag{15}
$$

在给定前缀处把终窗由 $f$ 换成 $w'$，质量比恰为 $V_{q_t}(x_t,w')/P_{x_t}^{q_t}(f)$。因此
$$
 \begin{aligned}
    \frac{D(ww';ff)}{p p'}
      &\ge\mathbb E\int_0^L
           \frac{V_{q_t}(x_t,w')}{p' P_{x_t}^{q_t}(f)}
                        \mathbf1_{\Delta_t\le e}\,d\Delta_t\\
      &\ge c e (d/2-2\sqrt e-o(1)).
 \end{aligned}                                                       \tag{16}
$$
第一式只保留原来 $f$ 续接有正质量的前缀；其余部分非负。第二式由 (14)–(15)，未满足 $V_{q_t}(w',f)\ge3p'/4$ 的前缀在 (14) 中只损失 $o(e)$，因为 $0\le J_t\le1$ 且 (13) 第二式控制末态。固定 $e$ 足够小就与 (12) 矛盾。

所以 $D(ww';ff)\gtrsim_C g$。按 $g$ 归一，这给 $[0,1]$ 内的损失 $\Delta$ 有固定正均值，故超过某个正常数的概率也有固定正底。把 $f$ 换回 $F$，损失只多了 $o(1)$ 的容许误差。确实 $V_q(F,F)-V_q(F\mathbf1_R,F\mathbf1_R)$ 非负且至多等于初图的差，归一倍数趋于一。得到 (2)。

若另有对 $(w,w')$ 的共同非负混合，则 $g\gtrsim p p'$ 可逐份积分。在 $\int g\le C\int p p'$ 时，满足 $g\le 2C p p'$ 的部分承载至少一半的 $\int p p'$，因而也承载固定正比例的 $\int g$。在该部分应用 (2) 即可。
