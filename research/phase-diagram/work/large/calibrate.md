# 周期盒二点的第一项修正与两位置的差

研究推导，待复核。取[常数模加权](torus.md)的参数 (1)，特别 $N\ge L$，$\chi\asymp L^2$，$0\le h\le A/L^2$。记 $\zeta=L^{-2}+N^{-1}$，$r=r_0\asymp\zeta^{-1/2}$。$U,J,F,\sigma$ 沿用[临界平移的两个格点核](shift.md#两个格点核)，其中 $U$ 是单位全格格林核，$F$ 是修正核，$J=-U*F$，$\sigma=J(0)>0$。在周期图上读全格核时取距零最近代表。令
$$
         V(x)=g(x)-G(x)+\frac{J(x)}{bN},\qquad
                G=(bW+q I-h P_0)^{-1},\quad q=h+(1-1/N)/\chi.
$$
有
$$
 \boxed{\begin{aligned}
       |V(x)|&\lesssim_* L\zeta/N,\\
       |V(x)-V(0)|&\lesssim_*
                    N^{-1}\big(L^{-1}+\zeta\langle x\rangle\big).
 \end{aligned}}                                                       \tag{1}
$$
差分式是推到邻边所需的精度。两式都在整个附加耦合窗口上一致。若 $L\le N\ll L^2$，最近邻在 $O(L^{-2})$ 附加耦合下的位移预计为 $L^{-2}$ 阶，第一式的误差在 $N\ll L^{3/2}$ 时仍大于这一量。

## 先消掉随位置不变的系数

令 $e=(0,x)$，用[精确测试的行和 (3)](recenter.md#一条端点展宽的边在原点)置
$$
  R(x)=D_e(0)-D_*g(x),\qquad a=\frac{\sum_x R(x)-1}{\chi}.
$$
因为 $K(x)=(D_*-1)g(x)-\mathbf1_{x=0}+R(x)$，连 $x=0$ 也成立，由[常数模校准 (2)](torus.md#选取质量的恒等式)有
$$
   \bar K=D_*-1+a,\qquad
                  g=G+\frac1N G*(a g-R).                            \tag{2}
$$
这是用同一常数消去整行的理由。$D_*$ 取决于实际的平均二点。

对尺度 $d\in[1,L]$、任意中心的光滑窗口 $\rho$ 有
$$
         \left|\sum_x\rho(x)R(x)\right|
                             \lesssim_* d^{-3}+\zeta/d .              \tag{3}
$$
按[展宽端点 (4)](recenter.md#一条端点展宽的边在原点)，只需处理
$$
             \sum_j T'_{0j}(g(x-j)-g(x))+\sum_j T'_{xj}g(j).         \tag{4}
$$
第零行偶，取两次平移的平均。第一项将差分移给 $\rho$，由[空间平均 (5)](torus.md#空间平均与初始误差)代价至多
$$
        \frac C d\sum_j |T'_{0j}|\min(1,|j|^2/d^2)
                         \lesssim_* d^{-3}.
$$
这里原行为 $O(\langle j\rangle^{-5})$，另有 $O(\epsilon\langle j\rangle^{-4})$ 支于 $|j|\le2r$，$\epsilon r\lesssim1$。第二项对任何固定测试中心 $z$ 有
$$
 \begin{aligned}
       \sum_{x,j}|T^z_{xj}|g(j)&\lesssim \ell,\\
          \sum_j |T^z_{xj}|g(j)&\lesssim\langle x-z\rangle^{-3}.     \tag{5}
 \end{aligned}
$$
事实上，在[测试的分层](torus.md#在真实二点上取对角测试)中，取外半径 $v$，间距 $u\lesssim v$，权大小至多 $C v^{-4}/u$。第一行按 $x$ 的 $u^3$ 个位置及 $j$ 的 $v$ 盒二点和 $O(v^2)$，费用 $O(u^2/v^2)$。第二行固定 $x$，在其附近取 $j$ 的 $u$ 盒，费用 $O(u/v^4)$，只需加 $v\gtrsim\langle x-z\rangle$。用 $\sum|\nu|\le2$ 即得 (3)。

取全盒常权得 $|a|\lesssim_*\zeta$。将任一平移的 $G$ 按到峰的距离 $d$ 分为二进层，每层是 $O(d^2)$ 乘尺度 $d$ 的光滑权，由[格林界 (6)](torus.md#空间平均与初始误差)成立。因此代入 (2)，用 (3) 和 $\sum|\rho|g\lesssim1/d$ 得
$$
      \|g-G\|_\infty\lesssim_* N^{-1}(1+L\zeta),\qquad
         \epsilon=\|g-U/b\|_\infty\lesssim_* L^{-1}.                \tag{6}
$$
最后用 $N\ge L$。这一步不能用初始的 $O(1/\sqrt N)$ 界替代。

## 保留全格修正

进一步有
$$
     \boxed{\quad
       \left|\sum_x \rho(x)(R(x)+F(x))\right|
                     \lesssim_* \frac1{L d^2}+\frac{\zeta}{d}.
            \quad}                                                  \tag{7}
$$
为此，把 (4) 两处 $T'$ 还原成全格 $2\Phi$，把 $g$ 换成全格 $G_\infty=U/b$。先记录无截断值
$$
  2\sum_{j\in\mathbb Z^3}
       \left[\Phi_{0j}(G_\infty(x-j)-G_\infty(x))
                                +\Phi_{xj}G_\infty(j)\right]=-F(x).
                                                                    \tag{8}
$$
这是[接触源的全格卷积](shift.md#全格上的局部主项)，与 $b$ 无关。下面的估计连同 (4) 原有误差即给 (7)。

* 去掉 $T'-T^0$。第一项按[第零行之差 (9)](torus.md#在真实二点上取对角测试)及第一遍的平移，费用
    $$
       \frac{C\epsilon}{d}\sum_j\langle j\rangle^{-4}
                        \min(1,|j|^2/d^2)\lesssim\epsilon/d^2.
    $$
    第二项设 $\rho$ 支撑于 $w$ 附近的 $C_1 d$ 盒。$|z-w|\le 2C_1 d$ 的 $\nu(z)-\mathbf1_{z=0}$ 绝对和至多 $C\epsilon d$，乘 (5) 第一行和 $C d^{-3}$。其外按 $l=|z-w|$ 二进层，质量至多 $C\epsilon l$，乘 (5) 第二行的 $C/l^3$，求和满足 (7)。
* 两个原测试中的 $g$ 换成 $G_\infty$。第一项先把 $G_\infty$ 取为在距零 $L/4$ 内相同、$L/3$ 以外为零的光滑截断，按 $L$ 周期延拓。由 (6) 作差后用窗口上的二阶平移，代价 $O_*((Ld^2)^{-1})$。在 $|x|\ge L/8$，截断版与未截断版在各自相邻 $r$ 的区域内，二阶差分各自至多 $C/L^3$，因 $c_0$ 已取小。由行的二阶矩，去掉这一截断只多付 $O_*(L^{-3})$，无须对跨越代表边界的尖角作差分。第二项只在原点附近取 $j$，由 (6) 及每行的 $\langle x\rangle^{-2}$ 界直接得到所需误差。
* 去掉测试本身的截断。第零行与全格行的绝对差之和为 $O(r^{-2})$，由[未截断估计和截断修正](../../../ising-to-o-n/work/phase-diagram/diagonal.md#三修正截断造成的系数误差)可见，故在第一项只需支付 $C/(r^2 d)$。在第二项，此次差核对给定 $x$ 乘 $G_\infty(j)$ 求和至多
    $$
                   C\big(r+\langle x\rangle\big)^{-3}.
    $$
    确实去掉的全格层按 (5) 第二行的计算只从 $v\gtrsim r$ 开始，新增修正大小 $O(r^{-5})$、$j$ 在 $r$ 盒，也给 $O(r^{-3})$。这个界在 $d$ 盒的平均至多 $C/(r^2 d)$，按 $r^{-2}\langle x\rangle^{-1}$ 即可。

## 卷积以后

由 (7)，$E=a g-R-F$ 在任意同样窗口的平均为 $O_*((L d^2)^{-1}+\zeta/d)$。乘 $G$ 的各层给
$$
    \|G*E\|_\infty\lesssim_* L\zeta,\qquad
    |(G*E)(x)-(G*E)(0)|
                         \lesssim_* L^{-1}+\zeta\langle x\rangle .     \tag{9}
$$
第二式用 $E$ 偶，在 $d>4\langle x\rangle$ 的层将 $G$ 和光滑截断一起作对称差，得到额外 $C |x|^2/d^2$，其它层在各自峰上分开估计。

最后 $\|G*F+J/b\|_\infty\lesssim_*1/L$。确实[全格修正核界 (3)](shift.md#两个格点核)给 $|F(y)|\lesssim\log(2+|y|)/\langle y\rangle^3$。在 $|y|\le L/4$ 内将 $G(x-y)$ 换成 $U(x-y)/b$ 的代价逐点为 $O(1/L)$，跨越周期时两者都至多 $C/L$。对于 $|y|>L/4$，周期和与全格和分别按 $|y|$ 分层，对任意 $x$ 用该层格林和至多 $C|y|^2$。因而 (2)、(9) 和 $U*F=-J$ 给出 (1)。
