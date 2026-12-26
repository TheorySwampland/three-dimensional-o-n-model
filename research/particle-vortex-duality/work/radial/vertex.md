# 质量壳上的一个复变量和有限阈值

**条件推导，待复核。** 取[实时间输入](causal.md#输入)和[延迟核](retarded.md)。记 $p=(m,\mathbf0)$，
$$
   T(k)=R_D(k)+H(k),\qquad P(k)=m^2-(p-k)^2,\qquad
                 T^\pm=P R_C^\pm
\tag{1}
$$
在两管中成立。这里只读时间分量 $T^0$，在静止系中具有空间转动不变性。以下 $\xi=k^0$，$a=(p-k)^2-m^2$，故 $s=k^2=2m\xi+a$。用
$$
  \mathcal T(\xi,a)=T^0\left(\xi,\sqrt{(\xi-m)^2-m^2-a},0\right)
\tag{2}
$$
记由 $R_D+H$ 的核作解析延拓的值。对根号的正负取平均，避免在根号零点引入奇性。

## 结论

$\mathcal T(\xi,0)$ 在 $\mathbb C\setminus[2m,\infty)$ 上单值解析。在每个有界域中有常数 $C,N<\infty$ 使
$$
        |\mathcal T(\xi,0)|\le C\Delta^{-N},\qquad
       \Delta=\min(1,\operatorname{dist}(\xi,[2m,\infty))).
\tag{3}
$$
在 $(2m,\infty)$ 的任一紧子段，边值可按[延迟核 (1)](retarded.md#核的定义)在实 $a$ 附近先对 $\xi$ 作 Gevrey 测试再取 $a=0$。这里两岸取相应的两管。特别是 (3) 排除阈值点的不可见指数奇性。无穷远另作估计。

## 根的次序

先取实 $a\le0$，$|a|$ 充分小，$b_0=m^2+a>0$。在光向坐标写
$$
       k^+=m+y,\quad k^-=m+b_0/y,\quad k_\perp=0,\qquad
       \xi=m+\tfrac12(y+b_0/y).
$$
在[截腿波数据的支撑 (5)](dyson.md#结论)上，$u^\pm,v^\pm\ge0$，$v=p-u$。记 $\kappa_\perp^2=\kappa^2+u_\perp^2$。分母为
$$
      L(y)=(y+v^+)(b_0/y+v^-)-\kappa_\perp^2 .
\tag{4}
$$
这是常数项加 $v^- y+b_0 v^+/y$。在 $y=\sqrt{b_0}$ 时 $k=(m+\sqrt{b_0},\mathbf0)$，所以
$$
       L(\sqrt{b_0})\le0,
$$
因 $(k-u)^2\le (2m-\sqrt{u^2})^2\le\kappa^2$。$a<0$ 时严格小于零。常数项严格为负，在 $a=0$ 也如此，因为 $v^0\ge\delta$。所有有限非零根都是正实的，分在 $\sqrt{b_0}$ 两侧。允许二次项或常数项退化时少一根。若 $y>0$ 命中根，$k-u$ 为未来类时，故
$$
              k^2\ge(\sqrt{u^2}+|\kappa|)^2\ge 4m^2,\qquad
              \xi\ge 2m-a/(2m).
\tag{5}
$$
在 $\xi>2m-a/(2m)$ 选 $y>\sqrt{b_0}$，每个命中的根关于 $\xi$ 导数为正。$a<0$ 时阈值本身也如此。沿 $\Im\xi>0$ 的边界与延迟读法同号，因 $k^0-u^0>0$。$a=0$ 且 $\xi>2m$ 的紧段上导数有共同正下界。事实上若二次式在 $y>\sqrt{b_0}$ 有重根，则正系数的凸函数 $L$ 在该处取最小值零，与 $L(\sqrt{b_0})\le0$ 矛盾。数据支撑在命中处为紧集。

对第二份空间符号有同一结论。合并两式消去根号，两个分母之积是 $\xi$ 的至多二次多项式，其零点均在 (5)。解析的分子对符号作偶化，原来的法向导数在偶化后再取，整函数 $H$ 的偶化也只依赖根号的平方。故 $\mathcal T(\xi,a)$ 在此割线外解析。核在靠近有限物理割线的一侧，可在每个命中点附近拆出解析因子乘 $(\xi-\lambda\pm i0)^{-1}$ 及固定阶导数，实根 $\lambda$ 对源参数和 $a$ 实解析。支撑内不命中的部分保持正距离。于是对 $\xi$ 的紧支 Gevrey 测试，实 $a$ 两侧的边值对 $a$ 光滑，且与原来的实边界一致。这里在 $a=0$ 附近只对避开 $\xi=2m$ 的物理开段作此断言。根和法向导数对参数的作用可用与[实边界核](retarded.md#核的定义)相同的平移估计。若在 Gevrey 拓扑取边值，先放大导数常数，再由光滑测试的逐阶收敛和高阶尾的一致控制取极限。

## 离壳的普通分布界

固定 $\xi$ 的紧盘，半径可取 $R>4m+4$，以下常数依赖此盘。实 $a$ 取在 $-d<a<0$，$d>0$ 充分小。对任意 $\psi\in C_c^\infty(-d,0)$，令 $\epsilon=\min(1,\operatorname{dist}(0,\operatorname{supp}\psi))$。有
$$
  \left|\int\mathcal T(\xi,a)\psi(a)\,da\right|
        \le C(\epsilon\Delta)^{-N}
                       \max_{j\le N}\|\psi^{(j)}\|_\infty .
\tag{6}
$$
证明用 $\xi$ 的 Cauchy 公式，把割线跳跃与远离目标的项分开。在大一圈的盘中取实、虚部平顶窗，在目标紧盘附近为一，$\bar\partial$ 落在窗上时，除靠近正割线的一个实部区间外，核离奇性有固定距离。让该实部区间位于 $[R+1,R+3]$，窗取 Gevrey 阶 $\beta$。那里根一致简单，前段的 Gevrey 读法使窗导数乘 $(\xi'-\xi)^{-1}$ 的积分有一致界，直至虚部趋零，且不依赖 $a$。故由上下半盘的 Cauchy 公式，除上述有界余项以外只需估计
$$
             \frac1{2\pi i}\int
            \frac{\chi(x)}{x-\xi}
             \big(\mathcal T(x+i0,a)-\mathcal T(x-i0,a)\big)\,dx ,
$$
$\chi$ 为固定实平顶窗。初步以 Gevrey 测试取边，$a<0$ 时连阈值在内均为简单根。跳跃由 (1) 正好是 $\widehat D^0_p$ 在 $(k^0,|\mathbf k|)=(x,\sqrt{(x-m)^2-b_0})$ 上的读数。在其支撑 $x\ge2m-a/(2m)$ 上有 $|\mathbf k|^2\ge -a\ge\epsilon$。可以乘一枚在 $x\ge2m$ 为一、$x\le2m-c\epsilon$ 为零的窗，取 $c$ 充分小。若 $\xi$ 为实且靠近 $2m$ 下方，窗另限于 $x>2m-\Delta/2$。一般情形也可用此限制，使 $|x-\xi|\gtrsim\Delta$。固定方向可以在角变量平均，$|\mathbf k|\,d|\mathbf k|=|da|/2$。于是在原动量中测试的固定阶导数至多损失 $(\epsilon\Delta)^{-N}$。由[普通动量分布界 (4)](causal.md#固定外动量的界)得到 (6)。这里从 Gevrey 测试延到光滑测试只需有限阶逼近。没有在 $\mathbf k=0$ 上直接限制普通分布。

## 取回壳值

仍在固定紧盘，设 $a=0$。合并符号后的分母多项式在 $\xi=0$ 至少为 $c(1+|\kappa|)^4$，因为此时 $k=0$，$u^2\le(m-\delta)^2$，而 $|\kappa|\ge m+\delta$。所有根实且至少 $2m$，次数至多二，因此在目标 $\xi$ 处模至少 $c_R\Delta^2(1+|\kappa|)^4$。在
$$
             |a|\le r=c_R\Delta^2
$$
以及源参数的同宽复邻域中，下界只减固定因子。偶化后的解析分子在固定紧盘、略扩大的 $a$ 范围有一致上界，仍有[正则化](retarded.md#核的定义)的 $\kappa$ 衰减。故 (2) 关于 $a$ 在该盘解析，且有粗界
$$
         \sup_{|a|\le r}|\mathcal T(\xi,a)|\le \exp(C\Delta^{-N}).
\tag{7}
$$
细说，源参数的 $l$ 阶导数可用 Cauchy 估计 $C^{l+1}l!r^{-l}$ 乘 $r$ 的固定负幂。在数据支撑的 $c r$ 邻域用 Gevrey 阶 $1<\beta_0<\beta$、宽 $c r$ 的单位核与稍小邻域的指标卷积作截断。除以 $(l!)^\beta$ 后求上确界，代价至多 $\exp(Cr^{-1/(\beta-\beta_0)})$，图上单位窗求和仍收敛。这解释了为何只先取粗界。

所用的取值原则如下。若 $G$ 在 $|z|\le r$ 上全纯且模至多 $e^A$，取 $n\ge C(1+A)$，则 Taylor 多项式 $P_n$ 在 $|z|\le r/2$ 上误差至多一。在 $[-r/2,0]$ 上设 $M=\max |P_n|$。由多项式的 Markov 不等式，$|P_n'|\le C n^2 M/r$，复系数可在每点按导数相位取实部。因此存在长度 $c r/n^2$、距两个端点也至少 $c r/n^2$ 的小段，在一固定相位下 $\Re P_n\ge M/2$。在小段取非负单位积分窗，其第 $j$ 阶导数至多 $C_j(n^2/r)^{j+1}$。取 $G(a)=\mathcal T(\xi,a)$，用 (6) 及 (7)，$n$ 只需 $\Delta^{-1}$ 的固定幂，遂得 $M\le C\Delta^{-N'}$。包含端点 $a=0$，故得 (3)。

这一取值步骤把粗 Gevrey 指数换成普通分布的有限幂。只在有限割线上知道逐点非切向极限，不足以替代 (6)。
