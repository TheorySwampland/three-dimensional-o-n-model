# 任意总次数的中性荷在一个标记点上的统一间隙

**研究推导，待复核。** 采用[删去整星](star.md)的三维 XY、$\pi,\eta,\Phi,\Psi,D_b(h),V$。$0<\beta\le\beta_c$，$\eta$ 无须平移不变。对任意中性有限整数表 $h$ 及任意 $h_i\ne0$，
$$
 \boxed{\qquad
       V(S_i)\le C_\beta\left(1-\frac{|\Psi(h)|}{\Phi(h)}\right).
 \qquad}                                                           \tag{1}
$$
常数不依赖 $\|h\|_1$、支撑、最大电荷或符号分布。因而任一非参考态和每个固定 $i$ 都满足
$$
       \sup_{h_i\ne0,\ \sum h=0}
                         \frac{|\Psi(h)|}{\Phi(h)}<1 .
$$
[原来的标记电荷结论 (11)](../../../ising-to-o-n/work/ising-ii/remote.md#任意一个标记电荷即可)在取上确界前要求总正荷有固定上界。下面使用一条真实格边上的变温导数。标记电荷很大时，只在一个可随电荷缩小的区间上积分。

## 选一条有热响应的边

固定邻边 $f=ij$，也用 $f$ 表示 $\delta_i-\delta_j$。只把它的强度乘 $t$，以下先取 $1/2\le t\le1$。两份态都作同一局部重加权，所得矩用下标 $t$。对任意中性表 $p$ 写
$$
  R_\pm(t,p)=\frac{\Phi_t(p\pm f)}{\Phi_t(p)},\qquad
  w(t,p)=\frac{\beta}{2}\big(R_+(t,p)+R_-(t,p)\big),\qquad
  a(t,p)=\partial_t\log\Phi_t(p)=w(t,p)-\beta\Phi_t(f).
$$
按角分部积分，
$$
       j_f=\frac\beta2(R_-(1,h)-R_+(1,h)),\qquad
                 \sum_{j\sim i} j_{ij}=h_i.
$$
选取一条 $|j_f|\ge1/6$ 的边。[带荷三角比较](../../../ising-to-o-n/work/infrared/charged.md#证明)给 $R_+(1,h)R_-(1,h)\ge\Phi(f)^2$。也可对两份独立参考角 $\theta,\theta'$ 用 Ginibre，取 $\cos(h\cdot(\theta+\theta'))$ 与 $\cos(f\cdot(\theta-\theta'))$。因此
$$
     a:=a(1,h)\ge\sqrt{j_f^2+\beta^2\Phi(f)^2}-\beta\Phi(f)
                    \ge c_\beta>0 .
$$

[任意背景荷下加一偶极 (1)](../xy/coin.md#结论)在当前强度 $t\beta$ 给
$$
      \left|\partial_t\log R_\pm(t,h)\right|
                 =|w(t,h\pm f)-w(t,h)|\le 2/t .
$$
这一步只把所选边的原强度视为 $t\beta$，在该文取全部箭头都保留时的单键比较，不需要沿整个格图改变参数。等式可先在任一足够大的自由盒使用，对固定荷再取极限。于是取只依赖 $\beta$ 的充分小常数 $\gamma>0$，有
$$
 \begin{gathered}
    I=[1-\delta,1],\qquad \delta=\gamma/a\le\tfrac12,\qquad
    H=\Phi(h),\\
    c a\le a(t,h)\le C a,\qquad
    c H\le\Phi_t(h)\le H,\qquad
    \Phi_t(h\pm f)\le C a H\quad(t\in I).
 \end{gathered}                                                       \tag{2}
$$
确实 $w(1,h)\asymp a$，所以 $w(t,h)$ 的变化至多 $C\delta a$。$\Phi_t(f)$ 的导数由有界性控制，用 $a\ge c_\beta$ 即可，再对 $a(t,h)$ 积分得到 $\Phi_t(h)$ 的比较。另外 $\Phi_t(f)$ 由单边下界一致离零。

## 只在所选区间积分

以 $S=\{f\}$ 采用[相同重数的两枚正弦 (3)](star.md#在同一张重数表上积分)，特别令
$$
 B_\pm(t)=\Phi_t(f)D_{t,b}(h\pm f)-\Phi_t(h\pm f)D_{t,0}(f).
$$
这里 $b$ 任取，并仍有 $D_{t,b}(h)\le C D_b(h)$。将该文 (5) 中的积分区间换为 $I$，常数**不依赖** $\delta$，即
$$
    \int_I |B_\pm(t)|\,dt
       \le C\sqrt{D_b(h)}
                     \left[\int_I(D_{t,b}(h\pm f)+D_{t,b}(h))\,dt\right]^{1/2}.
                                                                    \tag{3}
$$
事实上将 $1/(1+n)$ 换成 $u_n=\int_I t^n\,dt$ 后，$u_n^2\le u_n$ 且 $(n+1)u_n^2\le u_n\le2u_{n+1}$。这正是两次重数求和以及乘余弦时所用的全部权比较。

写
$$
      Y=a\int_I D_{t,0}(f)\,dt,\qquad
      Z=H^{-1}\int_I\big(D_{t,b}(h+f)+D_{t,b}(h-f)\big)\,dt,\qquad
      r=D_b(h)/H .
$$
由 (2)、(3) 和 $B_\pm$ 的定义，
$$
                  Z\le C Y+C\sqrt{r(Z+\delta r)} .                  \tag{4}
$$

## 用热导数代替有符号的角分部

对两份矩关于 $t$ 分别求导再作差，得
$$
 \begin{aligned}
   \partial_t D_{t,b}(h)
       ={}&\frac\beta2\big(D_{t,b}(h+f)+D_{t,b}(h-f)\big)
        -\beta\,\Re\Psi_t(f)\, D_{t,b}(h)-\beta\,\Phi_t(h)D_{t,0}(f)\\
       ={}&a(t,h)\,\frac{\Phi_t(h)}{\Phi_t(f)}\,D_{t,0}(f)
          +\frac{\beta}{2\Phi_t(f)}(B_+(t)+B_-(t))
          -\beta\,\Re\Psi_t(f)\,D_{t,b}(h).
 \end{aligned}                                                       \tag{5}
$$
第一项正系数至少为 $c a H$。左侧在 $I$ 的积分至多 $D_b(h)$，因为下端点的 $D$ 非负。故 (3) 给
$$
                    Y\le C r+C\sqrt{r(Z+\delta r)} .
$$
与 (4) 合并解得 $Z+Y\le C r$。

最后 $D_{t,0}(f)$ 乘两份配分比后在 $[0,1]$ 有非负系数展开。区间 $I$ 在最右端，故其平均值控制整个 $[0,1]$ 上的平均值。配分比有定界，因而
$$
     V(\{f\})=\beta\int_0^1 D_{t,0}(f)\,dt
                        \le C\delta^{-1}\int_I D_{t,0}(f)\,dt
                        \le C Y\le C r .
$$
由[整星和一条边的比较 (1)](star.md#结论)，再选 $b$ 使 $\Re(e^{-\mathrm i b}\Psi(h))=|\Psi(h)|$，即得 (1)。

## 一次独立的均匀角重抽

固定 $i$，令 $\widehat\pi_i$ 由 $\pi$ 将 $i$ 处的角独立重抽为均匀角所得。存在 $\epsilon=c_\beta V(S_i)\in[0,1]$，使任一绝对可和 Fourier 展开、各系数非负的函数 $F$ 满足
$$
       |\eta(F)|\le (1-\epsilon)\pi(F)+\epsilon\widehat\pi_i(F).
$$
原图下非中性整数表的矩在两态中均为零，由[全零角比较和总体转角](../../../ising-to-o-n/work/continuity/state.md)。中性表中不含 $i$ 的仍用普通逐荷比较，含 $i$ 的用 (1) 即得。允许任意有限多点的场或键强趋于无穷后再取归一极限。

这个结论给正 Fourier 系数测试上的上界，尚未得到对任意可测事件的概率支配，也未得到使标记点的比值趋于一的荷列。
