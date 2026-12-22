# 只给振幅时一切受控横向二点的首阶涨落

**研究推导，待复核。** 固定 $N\ge3$，W 和[可积纪录上的全色磁链](../polar/all.md#恢复全部含磁腿的词)。取正交投影 $P$，$2\le d=\operatorname{tr}P<N$，$\lambda=d/N$。$X,Y$ 分别是 $P$ 内的两根正交实轴，均含 $\sqrt2$。给实场 $t X_f$，$f\ge0$ 光滑紧支且不恒零，$p=G*f$。在充分大的有限偶周期图中给定**全图**平方振幅 $a_i=|P s_i|^2$，本页的条件期望记为帽。任取实光滑紧支窗 $h,k$，暂要求 $|h|,|k|\le C f$；$g$ 为另一个实光滑紧支窗，可在场支撑外。写 $p_h=G*h$ 等。所有箭头都先取热力学、格距，再送 $t\to\infty$，用绝对误差上极限。

## 结论

振幅给定后 $Y$ 在块内为无场横向分量。写
$$
 C_a(h,k)=\widehat{Y_h Y_k},\quad
 W_a(h,k)=t\big(C_a(h,k)-\langle Y_h Y_k\rangle_t\big),\quad
 X_g^\circ=X_g-\langle X_g\rangle_t .
$$
$C_a$ 在加场后的条件角图计算，使用全部实际半径。则
$$
 \boxed{\begin{aligned}
     &\limsup_{t\to\infty}\limsup_R
                         \langle W_a(h,k)^2\rangle_t<\infty ,\\
     &\langle W_a(h,k) X_g^\circ\rangle_t
                  \longrightarrow \int g\,p_h p_k/p ,\\
     &t\,\mathbb E_t\operatorname{Cov}_t(X_g,Y_hY_k\mid a)
                  \longrightarrow -\int g\,p_h p_k/p .
 \end{aligned}}                                                       \tag{1}
$$
第二式与第三式保留正负号。对 $k=f$，$W_a(h,f)=\widehat{X_h^\circ}$ 为准确的共同转角式，见[振幅预测 (3)](learn.md#一块内的横向响应)。这里得到一般 $h,k$ 的投影。在可用的连续空间中 $p_h p_k/p$ 即该投影的势函数。未断言 $W_a$ 的极限只有这份高斯分量。

## 两个上界

令 $S=P-\lambda I$，$v=g/p$，记
$$
           B_g=\frac{D_S^\circ(v)}{\alpha(1-\lambda)}
                                    - t X_g^\circ .
$$
$D_S^\circ$ 减去真实均值，且是 $a$ 的函数。由[线性预测 (1)](learn.md#线性预测只读一项)，
$$
      \lim_R\langle B_g^2\rangle_t
             =\frac{\operatorname{tr}S^2}{4\alpha^2(1-\lambda)^2}
                                                     (v,v)_K .       \tag{2}
$$
特别 $t(X_g-\widehat X_g)=\widehat B_g-B_g$。

另一方面，给定 $a$ 的图是 $d$ 维球面模型，纵源和测试都带该图实际半径。用[锥管的四次余项 (4)](../amplitude/transverse.md#精确的后验与两条解析界)，对 $|h|\le C f$，
$$
      \big|\widehat {Y_h^4}-3 C_a(h,h)^2\big|
                    \le C' C^4 t^{-2} C_a(f,f).
$$
这一步也可直接在该余项除以横场强的四次幂后送横场趋零。归一同乘两轴的 $\sqrt2$ 已在场强和窗权中。将两边取期望，左边括号的均值为原图 $Y_h$ 的四阶累积量减 $3\operatorname{Var}_t C_a(h,h)$。原图累积量在固定 $t$ 时由 W 趋零，$\langle C_a(f,f)\rangle_t\to G(f,f)$，故得 (1) 首式；不同端窗用极化。

## 条件三阶响应

由磁链，
$$
  \lim_R\langle B_g\,Y_hY_k\rangle_t
           =\int g\,p_h p_k/p .                                    \tag{3}
$$
确实 $X_g^\circ$ 对这份横向乘积的协方差趋零。$D_S^\circ$ 的一张量两磁端只能在两端都是横色时给 $\alpha(1-\lambda)\int v p_h p_k$。来自纵源的同色项在减去均值时消去，不留下任何 $t$ 相关项。

由 (1) 首式及 (2)，
$$
   |\langle \widehat B_g Y_hY_k\rangle_t|
     =|\langle \widehat B_g W_a(h,k)\rangle_t|/t
     \longrightarrow0 .
$$
拿 $\widehat B_g-B_g$ 与 $Y_h Y_k$ 配对得 (1) 末式。全协方差公式给次式，因为原图两个方向渐近高斯独立，乘 $t$ 以前先取格距极限。亦即在固定振幅表上，把纵场从 $tf$ 改为 $tf+\epsilon g$ 时，$C_a(h,k)$ 在零处的导数，乘 $t$ 后对原来振幅表取平均，恰有 (1) 的负号极限。

## 对横向四阶的必要下界

以 $\kappa_{a,4}(h)$ 表给定 $a$ 后的 $Y_h$ 四阶累积量。对任意有限组系数 $c_j$ 及受控窗 $h_j,k_j$，记
$$
      W_*=\sum_j c_j W_a(h_j,k_j),\qquad
      r_*=\sum_j c_j p_{h_j} p_{k_j}/p .
$$
将 (1) 次式与线性纵窗作 Cauchy，得到
$$
      \liminf_{t\to\infty}\liminf_R\operatorname{Var}_t W_*
                    \ \ge\ \sup_{g\ne0}\frac{(\int g\,r_*)^2}{G(g,g)} .
                                                                    \tag{4}
$$
取单一 $h=k$ 时，左边也是 $\liminf_t\liminf_R(-t^2/3)\mathbb E_t\kappa_{a,4}(h)$，由上面的四阶分解。

在牛顿核平台右边等于 $\|r_*\|_\nabla^2$，能量规范为 $(4\pi)^{-1}\int |\nabla r_*|^2$。确实 $p$ 在紧集上有正下界，远处与 $|x|^{-1}$ 可比，$p_h p_k/p$ 在无穷远为 $O(|x|^{-1})$，梯度为 $O(|x|^{-2})$，故属齐次能量空间。用紧支光滑势的稠密性即得等式。例如令 $r=p_h/p$，
$$
         \|p r^2\|_\nabla^2
             =\frac43\int h p r^3-\frac13\int f p r^4 .
$$
对 $p,pr$ 的 Poisson 方程分别乘 $p r^4,p r^3$，积分分部消去含 $\nabla p$ 的项即得，边界由上述衰减消失。对 $h=f$，(4) 取等；一般是下界。

此外令 $g$ 为任意实窗，并将 $B_g$ 投影到**块内全部横向色**的二阶磁多项式。每一横向轴由 (3) 给同一个核，轴间二次 Wick 子空间在极限相互正交。$\widehat B_g$ 对任一对受控窗的极限投影为零。因此
$$
    \liminf_{t\to\infty}\liminf_R
             t^2\mathbb E_t\operatorname{Var}_t(X_g\mid a)
      \ \ge\ \frac{d-1}2\,(v,v)_{G^2}
                   \quad\text{若 } \operatorname{supp}g
                                      \subset\{f>0\}.               \tag{5}
$$
为见常数，用单条横色的高斯二次型 $\tfrac12\int v{:Y^2:}$，其与 $Y_hY_k$ 配对正是 (3)，平方范数为 $(v,v)_{G^2}/2$。在 $v$ 的紧支上点分裂逼近，所有平滑磁窗可取在 $f>0$ 内故受控。$G^2$ 局部可积使二次型按二阶均方收敛，有限组合先用格点高斯矩取限，再逼近。加上其它横色的正交贡献即得。此下界与 (2) 的上界同时成立，还不能消去两者间的差。
