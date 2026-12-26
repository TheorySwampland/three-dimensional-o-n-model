# 用圆角把有限割线从下接到保留的角带

**原格定理，研究推导待复核。** 在三维零场自由 XY 的 $\beta_\chi$，取[同高延伸](extension.md#从直臂到正多边形)的记号。此前[割线的删角估计](../modular/secant.md#割线)给有限割线的上界。下面给相反的比较，再扣去同一份完整的条带缺额 $X$。它适用任一固定的有限时间窗，允许压强、条带率和角密度在所取格距上都无界。

## 一只时间窗

设 $\psi\ge0$ 是支在 $[-a,a]$ 上的 $C^1$ 函数，$a\ge1$，写
$$
    [f]_s=\int_{\mathbb R}\psi(t-s)f(t)\,dt,\qquad
    Y^{>b}(t)=\int_b^{\pi/2} J_\infty(e^t,\theta)\,d\theta .
$$
采用[有限时间选取](../modular/selection.md#前缀和尺度)中的非负代价 $Z$，再加入[延伸式](extension.md#从直臂到正多边形)的 $\mathcal B$、[单肩变分](../modular/variation.md#单个开角)的 $V_*$ 及[公共顶弧](../modular/shelf.md#公共顶弧)所需各项。负时间可取一份常数上盖。仍有 $\int_0^{k\log2} Z\lesssim P_k$。在 $0<s<T$ 时令
$$
     B_T(s)=1+\int_0^T (1+|t-s|)^{-2}Z(t)\,dt .
$$
存在固定 $\delta>0$，使对充分小的 $v>0$，只要 $\min(s,T-s)\ge C_a(1+|\log v|)$，就有
$$
 \boxed{\begin{aligned}
  [Y^{>v^{1/16}}-X]_s+[\mathcal C_v]_s-C_\psi v^\delta B_T(s)
      &\le [F_v-X]_s \\
      &\le [Y^{>v^4}-X]_s+C_\psi v^\delta B_T(s).
 \end{aligned}}                                                     \tag{1}
$$
$\mathcal C_v\ge0$ 是下面给出的[两份外包条件信息](extension.md#同高的两个图形)除以 $v$ 后的加权和。常数可对 $a$ 和 $\|\psi\|_{C^1}$ 有共同上界的试验一致取。上界直接将[割线的窗口式 (3)](../modular/secant.md#窗口)用于 $\epsilon=v^4$ 及硬角权 $\mathbf1_{\theta>\epsilon}$，用固定指数核上盖 $\psi$。

## 固定边数的圆角

取 $n\ge 10^7$，$\phi=\pi/(2n)$，$m=\tan\phi$，$d=d_n=2nm$。对 $Q>r>0$ 记
$$
     D_*(Q)=D(Q)-\pi Qs_*,\qquad
     g(t)=Y(t)-X(t),\qquad
     L_n(t)=\int_0^\phi J_\infty(e^t,\theta)\,d\theta+2U_{4\phi}(t).
$$
$U$ 是[单肩误差](../modular/solo.md#误差)。按[圆角多边形的径向导数 (3)](../action/polygon.md#径向导数的共同主项)，设 $z=\log r$，有
$$
  \partial_z\mathcal P_n(Q,e^z)=d K_n(Q,z)-(d-\pi)g(z),\qquad
  0\le K_n(Q,z)\le L_n(z).
                                                                    \tag{2}
$$
确实 $K_n$ 是该式中 $4nr^2\int_0^\phi w\Delta$ 除以 $d$。在 $0<\theta<\phi$ 上用 $w\le m\sin\theta$，以及 $r^2\sin\theta\,\Delta\le W_{2\phi}$，所得上界正为 $L_n$。在 $r=Q$ 处两图相同，故
$$
    |\mathcal P_n(Q,r)-D_*(Q)|
          \le C\int_{\log r}^{\log Q} Z(u)\,du .                   \tag{3}
$$
这里 $C$ 与 $n$ 无关。

回到[同高延伸 (3)](extension.md#从直臂到正多边形)，令 $q=e^t,r=(1-\eta)q,Q=\lambda q$，其中 $0<\eta<1/4$，$0<v\le\eta m/4$，$\lambda=1+v/(2m)$。写 $b=\log\lambda$，$c=\log(1-\eta)$，$R(t)=\mathcal P_n(Q,r)-D_*(Q)$。链式公式给
$$
  \frac{q}{d}\partial_1\mathcal P_n(Q,r)
      =\lambda^{-1}\left[
        \frac\pi d g(t+b)+\frac{d-\pi}d g(t+c)
            -K_n(Q,t+c)+\frac{R'(t)}d\right].
                                                                    \tag{4}
$$
坐标导数也可直接按共同进入式求取。对固定的正长度边和弧，根增量在各自的相对内部随参数连续，由单点界支配，可先分别积分再作联合移动。

由于 $|b|+|c|\lesssim\eta$，在窗口内将 $g(t+b),g(t+c),L_n(t+c)$ 都平移回去，误差至多为 $C_\psi\eta B_T(s)$。对 $R'$ 作分部积分，由 (3) 同样只付 $C_\psi\eta B_T(s)$。再计入延伸式中的直边误差，得到
$$
 \begin{aligned}
   [F_v-X]_s
     &\ge [\mathcal C_{n,v,\eta}]_s+[g-L_n]_s\\
     &\quad -C_\psi\left[\eta+
            v n^3\eta^{-2}(1+|\log(\eta m)|)^2\right]B_T(s) .
 \end{aligned}                                                      \tag{5}
$$
所用时间只须覆盖 $s+[-a-2,a+2]$ 及其向左平移 $|\log(\eta m/8)|$ 的一份。

## 一批边数共用一次角预算

取 $\eta=v^{1/8}$，令连续辅助角 $x$ 的范围为 $0<x<H=v^{1/8}$。给它密度 $p x^{p-1}/H^p$，其中 $0<p<1/2$ 只须选一次。仅对 $x\ge h=v^{1/6}$ 的部分使用 (5)，取
$$
     n(x)=\left\lceil\frac\pi{2x}\right\rceil ,\qquad
     \mathcal C_v(t)=\int_h^H \mathcal C_{n(x),v,\eta}(t)
                                         \frac{p x^{p-1}}{H^p}\,dx .
$$
此时 $x/2\le\phi\le x$，$n\lesssim v^{-1/6}$，故 $v\le\eta m/4$。括号中的误差至多 $C v^{1/8}$。其余 $x<h$ 的概率为 $v^{p/24}$，只用 $F_v\ge0$，相对 $g$ 付这一概率乘 $[Y]_s$ 即可。

对 $L_n$ 的单肩部分使用[有号误差 (1)](../modular/variation.md#单个开角)并在窗口上分部积分。因 $C_{4\phi}\lesssim \phi^{2/3} Y$ 和 $N_{4\phi}\lesssim \phi^{1/12}Y$，有
$$
 [L_n]_s\le
 \left[\int_0^{\pi/2}
   \left(\mathbf1_{\theta\le x}
       +C_0\frac{x}{\theta}\mathbf1_{x\le64\theta}\right)
                J_\infty(e^t,\theta)\,d\theta\right]_s
          +C_\psi H^{1/12}B_T(s) .                                  \tag{6}
$$
这里 $C_0$ 为模型常数，第二个角权来自该文的远臂 $F_{4\phi}$，其下端是 $\phi/32$。

将 (6) 的非负角权放大为对 $0<x<H$ 的完整积分。第一项得到 $1-\min((\theta/H)^p,1)$，第二项至多为
$$
         C_1 p\min\{(\theta/H)^p,H/\theta\}.
$$
选 $p$ 充分小使 $C_1 p\le1$。相加在全部角度至多为一，在 $\theta>\sqrt H$ 至多为 $C_1 p\sqrt H$。从 $Y$ 中扣除这份平均代价后，至少还剩 $Y^{>\sqrt H}-C_1p\sqrt H\,Y$。由 (5) 即得 (1)，例如可取 $\delta=\min(1/100,p/24)$。上述平均只用离散的一批正多边形，取整带来的角度变动已在 (6) 中计入。

## 反向的删角比较

若 $0\le m_\epsilon(\theta)\le\min((\theta/\epsilon)^p,1)$，$p>0$ 固定，将对应角积分记为 $Y_\epsilon$。在 (1) 中取 $v=\epsilon^{32}$，则
$$
      [F_{\epsilon^{32}}-X]_s
       \ge [Y_\epsilon-X]_s+[\mathcal C_{\epsilon^{32}}]_s
                   -C_\psi\epsilon^{\min(p,32\delta)} B_T(s) .      \tag{7}
$$
确实在 $\theta\le\epsilon^2$ 上该角权至多 $\epsilon^p$。这适用于[角输运的保留权](../modular/angle.md#真实格点读数)。与原有的[正向比较](../modular/secant.md#窗口)合用，完整条带缺额不变，保留角权夹在一长一短两条实际割线之间。两条割线的长度不能在该估计中直接取成相同。

这些式子并未单凭正项排除 $Y^{>b}-X$ 的负漂移。[取极限时的误差](limit.md)只涉及角度零点的一份质量。
