# 格点只需宽合格性，较小的幂可在磁极限检验

**研究稿，待复核。** 三维临界自由 XY。假设格点磁场满足 W，取有[宽合格性 (1)](erasure.md)的二进半径列 $R=2^j$，允许任意固定 $3/2<\rho<3$。设一荷、二荷的分离核沿该列收敛，记极限二点为 $G,K$。这里只在轴上对 $K$ 先写 $K(t)=K(te_1)$。

## 结论

若对某个 $\gamma<2$，磁极限有
$$
                          G(t)\lesssim t^{-\gamma}
                                        \quad(0<t\le1),             \tag{1}
$$
则[二荷链](chain.md)、[第二次秩一](rankone.md)、[磁链闭合](identity.md)及其后的[时间分解](palm.md)、[时间半群](time.md)、[全程低尾](short.md)仍成立。可以取更大的 $\gamma$ 使 $3/2<\gamma<2$。下文的格点估计仍使用原指数 $\rho$，在极限上使用 $\gamma$。特别地，全部单质量磁极限都允许这一扩充。

## 将荷二上界从内侧传回原点

先证
$$
                        K(t)\lesssim t^{-2\gamma}
                                        \quad(0<t\le1).             \tag{2}
$$
选 $\max(\rho,\gamma)<p<3$，固定二进 $0<t\le1$，在二进 $s\le t$ 上最大化 $s^p\sqrt{K(s)}$，记最大点为 $r$。原合格性保证最大值取到。沿原子列，格点 $rR$ 最终都满足指数 $p$ 的合格条件，常数独立于 $t,r$。具体地，在每个固定二进 $s\le r$，比 $s^p b(sR)/(r^p b(rR))$ 的上极限至多一。对固定 $r$，小 $s$ 的尾一致由 $C_r s^{p-\rho}$ 控制，先去掉尾再处理有限项，得全部二进值上界二。任意半径再用单调性补齐。由[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)也有 $g(rR)\gtrsim X_{rR}/(rR)^3$，常数同样统一。

在这些半径用[对外传递 (2)](../spectrum/transfer.md#只在起点作假设)，固定外倍率 $1/r$。该结论的常数不依赖此倍率，故
$$
                   \frac{b(rR)}{g(rR)}
                           \lesssim \frac{b(R)}{g(R)} .
$$
取极限，得 $\sqrt{K(r)}\lesssim G(r)$。于是
$$
       t^p\sqrt{K(t)}
            \le r^p\sqrt{K(r)}
            \lesssim r^pG(r)\lesssim t^{p-\gamma}.
$$
单调插值给 (2)。这里的传递只在每个已固定的倍率上使用。若只假设本子列磁高斯，所引传递的四窗亏损也可以在该子列上使用。确实每个固定 $r$ 都只涉及有界倍数的原窗，且 $g(rR)\asymp_r g(R)$，所以亏损的相对收敛不变。

## 局部平滑的行和

要保留[联合标量重构](../../embedding/association/harmonic-complete.md)，尚需要全部有序词的行和，单有两个二点幂并不直接够用。对二进 $h\le R$ 取
$$
      U_h=g(h),\qquad
      B_h=\max_{l\le h,\ l\ {\rm 二进}} (l/h)^p b(l).
$$
[任意多枚二荷的格点行和 (1)](../../embedding/association/harmonic-row.md#结论)中可直接用 $U_h,B_h$ 为两类权。为核实这处更改，原证明先只在单个或两个中心取[反射范数 (3)–(4)](../../embedding/association/harmonic-row.md#一个小偶极上的加荷)。其二荷输入只有 $k(h)\lesssim B_h^2$ 及 $A(v)\lesssim B_h$ 于 $|v|_\infty\ge h$。前者由定义，后者正是[近腿上界 (1)](../../embedding/association/residence-power.md#结论)在指数 $p$ 的结论。若用固定更小倍数的 $h$，$B$ 至多放大该倍数倒数的 $p$ 次方。余下的行和归纳只用上述反射估计及每个中心按 $B_h/U_h$ 给的系数，全部同时取同一 $h$。故原来的行和常数仍与标签数无关。

对每个固定二进 $u=h/R\le1$，
$$
      \limsup_R \frac{B_h}{b(R)}
          \le \sup_{v\le u,\ v\ {\rm 二进}}
                         (v/u)^p\sqrt{K(v)}
          \lesssim u^{-\gamma} .
$$
这里仍用原合格性控制小 $v$ 尾，$p>\rho$ 足够。又 $U_h/g(R)\lesssim u^{-\gamma}$ 在极限上成立。对固定词长 $n$、最小欧氏时间隙 $t\le1$，取二进 $u$ 为 $ct/\log(e+n)$ 的下邻值，$c$ 足够小。先取格距极限便得
$$
       |S_{\mathbf q}|\le
           \left[C\left(\frac{\log(e+n)}{t}\right)^\gamma\right]^{l/2+m}
$$
于 $l$ 枚一荷和 $m$ 枚二荷，$l+m=n$。一般最小空间间距取 $u\asymp ct/n$ 同理。这里的常数不依赖词长与时间隙，格点门槛可以依赖它们。

## 余下证明的指数

上述有序行和及 $\gamma<2$ 即给[有序截断和全部连续转角](../../embedding/association/harmonic-complete.md#任意位置的二荷与连续空间旋转)。[平分推进 (8)](boost.md#平分推进量)所需 $\rho$ 可换成 $\gamma$，因其直接输入为 (2)。[链的核范数 (1)](chain.md#规范)也只用两个极限二点的幂。由此时间非负的算子论证、稳定性及矩阵标记均可照用。涉及格点重合误差、最大格时间和去对角的地方则保留 $\rho$，因为[分格证明](chain.md#实际时间的幂)只要求能取奇数 $q$ 使 $(3-\rho)q>3+\rho$。故没有把 (1) 当作格点在任意小的相对半径上的一致幂界。
