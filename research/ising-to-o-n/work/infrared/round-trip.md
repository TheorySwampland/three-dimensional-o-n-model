# 固定两端往返次数的反例

[两端收缩 (10)](two-port.md#固定两端来回次数) 的逐次数单调性，对每个实 $\alpha>0$ 都会失败。以下只用单位对角、最大度数三的精度矩阵，每枚标记位于不同点。反例针对更强的逐次比较，不决定原式 (7)。

## 三条主路径

选常数 $\lambda$ 满足
$$
          \frac{\alpha+3}{\alpha+2}<\lambda<
                  \frac{\alpha+2}{\alpha+1}.
$$
取整数 $L\ge2$。从端点 $i$ 到 $j$ 作一条链
$$
        i,\ B_1,\ldots,B_L,\ x,\ C_1,\ldots,C_L,\ j .
$$
链边的精度非对角元取 $-\epsilon$。另添 $i C_1$ 和 $B_L j$ 两条边，各自取 $-\epsilon^{L+2}\lambda^L$。其余非对角元为零。固定 $L$ 后充分小的 $\epsilon>0$ 给出严格对角占优的正定矩阵。旧标记 $S$ 是全部 $B,C$ 点，新增点是 $x$。记
$$
     b_*=\prod_{\ell=1}^L(1-t_{B_\ell})^{-1},\qquad
     c_*=\prod_{\ell=1}^L(1-t_{C_\ell})^{-1},\qquad
     w=(1-t_x)^{-1}.
$$
沿用两端收缩的 $Q,a,b,c,W_m$。先令 $\epsilon\downarrow0$。在 $T=0$ 附近局部一致地，
$$
   (\det Q)^{-\alpha}\to(b_*c_* w)^\alpha,\quad a,b\to1,\qquad
   \epsilon^{-2L-2} c\to b_*c_*w+\lambda^L(b_*+c_*).
$$
最后一式按 $Q^{-1}$ 的游走展开。最低次项只有主链、只走 $B$ 的捷径和只走 $C$ 的捷径。经两条捷径逆穿 $x$ 的路径是 $2L+6$ 次，重复边的游走也不贡献最低次。

## 添加中点的代价

令 $r=2m$。将上述三项的 $r$ 次幂按重数 $(a_0,b_0,c_0)$ 展开，三数之和为 $r$。去掉公共因子 $\epsilon^{(2L+2)r}$，取旧标记系数后得到极限权
$$
 \frac{r!}{a_0!\,b_0!\,c_0!}\,
 \left[\lambda^{b_0+c_0}
        (\alpha+r-c_0)(\alpha+r-b_0)\right]^L .
$$
再取 $t_x$ 的系数恰多乘 $\alpha+a_0$。因此
$$
      \lim_{\epsilon\downarrow0}
             \frac{[S+x]W_m}{[S]W_m}=\alpha+\mathbb E_r a_0 ,
$$
右侧以该有限和归一化。

括号内的量是 $f_r(b_0) f_r(c_0)$，其中
$f_r(h)=\lambda^h(\alpha+r-h)$。相邻比值为
$\lambda(\alpha+r-h-1)/(\alpha+r-h)$，随 $h$ 严格下降。$r=2$ 时 $f_r$ 唯一最大点是零，$r=4$ 时是二。两种情况下两个独立最大点都符合 $b_0+c_0\le r$。故
$$
    \lim_{L\to\infty}\lim_{\epsilon\downarrow0}
           \frac{[S+x]W_1}{[S]W_1}=\alpha+2,\qquad
    \lim_{L\to\infty}\lim_{\epsilon\downarrow0}
           \frac{[S+x]W_2}{[S]W_2}=\alpha .
$$
先取充分大的有限 $L$ 再取充分小的正 $\epsilon$ 即给严格反例。

这里同一个中点在两次往返时失去权重，是因为分别经过两组标记的捷径可以共同承担旧标记。原同圈判据还对往返次数求和。在此族里先固定 $L$ 时，$c(0)$ 趋零，较高次数的权迅速消失，故逐次反例本身不构成同圈判据的反例。


## 分离的两种零荷源

同一图也排除了先给单向路径数作 Poisson 求和、再在一切强度比较的办法。取 $u,v$ 为两端到内点的非负连接权，对 $z>0$ 记
$$
          H_z(T)=(\det Q)^{-\alpha}\exp(z u^\top Q^{-1}v).
$$
此处 $u,v$ 可以不同。若 $N=2\alpha$ 为整数且至少二，此式正是沿两个零向量 $e,f$ 加场的高斯积分，$e^2=f^2=0,\ e\cdot f=1$，内点场为 $\sqrt z(u_\ell e+v_\ell f)$，略去共同常数。其新增标记比 $[S+x]H_z/[S]H_z$ 不一定随 $z$ 不减。

事实上取 $z=\eta\epsilon^{-2L-2}\lambda^{-2L}$，$\eta>0$ 固定。先送 $\epsilon\downarrow0$，两系数可以在极限级数上计算。展开指数后，旧标记系数是对所有 $a_0,b_0,c_0\ge0$ 的求和，单项为
$$
  \frac{\eta^{a_0+b_0+c_0}}{a_0!b_0!c_0!}
    \left[F(a_0+b_0)F(a_0+c_0)\right]^L,\qquad
              F(h)=(\alpha+h)\lambda^{-h}.
$$
新标记仍多乘 $\alpha+a_0$。$F$ 唯一最大点是二。以 $F(2)^{2L}$ 除后可用阶乘权控制，令 $L\to\infty$ 只余
$(a_0,b_0,c_0)=(a_0,2-a_0,2-a_0)$，$a_0=0,1,2$。新增标记比的极限为
$$
     \alpha+
     \frac{\sum_{a_0=0}^2 a_0\,\eta^{4-a_0}/(a_0!(2-a_0)!^2)}
          {\sum_{a_0=0}^2 \eta^{4-a_0}/(a_0!(2-a_0)!^2)}.
$$
对此式求 $\log\eta$ 导数得到 $-\operatorname{Var}(a_0)<0$。固定两个不同的正 $\eta$ 再依上述次序选有限参数即可。此处没有检验 $z=0$ 的导数，也未包括 $u=v$ 的同向场。
