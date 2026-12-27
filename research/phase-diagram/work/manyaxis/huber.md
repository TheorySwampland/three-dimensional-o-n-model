# 给每个点留固定容差后，投影输运只需真实磁窗

**研究推导，待复核。** 用[单隐轴的双号压强](symmetric.md)。取该页任意有限图、去掉一根轴 $T$ 的可见自旋表 $z_i$，$G_{ij}=\mu(\omega_i\cdot\omega_j)$。任意非负点权 $a_i$，记
$$
      W=\sum_i a_i,\qquad V=\sum_{ij}a_i a_j G_{ij},\qquad
      \Psi(t)=\log\mu e^{t\sum_i a_i T_i}.
$$
以下只读正权处的可见表。$D(\nu\Vert\mu)$ 可用整根自旋的相对熵，若只给出投影律则只用它相对于参考投影的熵。

## 结论

任给 $\nu^\pm$，写 $D=D(\nu^+\Vert\mu)+D(\nu^-\Vert\mu)$。对 $0<\delta\le1$ 有一份耦合满足
$$
 \boxed{\qquad
   E\sum_i a_i (|z_i^+-z_i^-|-\delta)_+
       \le C\inf_{s>0} \frac{D+\Psi(s/\delta)}s
       \le C\delta^{-1}\sqrt{D V}.
    \qquad}                                                       \tag{1}
$$
这里仍按同一张原图计算真实磁二点。若只需比较两个条件事件所能取到的最小费用，右侧也适用。

## 在任意一对输运势之间留出二阶导数

令 $\varphi_h(x)=|x|^2/(2h)$ 于 $|x|\le h$，其它点取 $|x|-h/2$，$c_h(x,y)=\sum_i a_i\varphi_h(x_i-y_i)$。它从上覆盖相应的超额费用。取一对连续输运势 $f(x)+g(y)\le c_\delta(x,y)$，只在投影表的紧支撑上要求。置
$$
       B(x)=\inf_y(c_\delta(x,y)-g(y)),\qquad
       F(x)=\sup_z\left(B(z)-\delta^{-1}
                                    \sum_i a_i|x_i-z_i|^2\right).
$$
前者在紧支撑上取下确界，作为全欧氏空间上的函数。后者在全欧氏空间取上确界。则 $f\le B\le F$，且 $F(y)\le-g(y)$。最后一步因 $B(z)\le c_\delta(z,y)-g(y)$，而 $c_\delta(z,y)\le (2\delta)^{-1}\sum_i a_i|z_i-y_i|^2$。

两份函数的每点 Lipschitz 常数都至多 $a_i$。前者由下确界，后者可在平移 $x$ 时同时平移 $z$。在坐标 $\sqrt{a_i}x_i$ 上 $B$ 减去平方范数除以 $2\delta$ 后为凹函数。故 $F$ 加上平方范数除以 $\delta$ 后为凸，减去平方范数除以 $\delta$ 后为凹。后一个结论可把
$$
         B(z)-|x-z|^2/\delta-|x|^2/\delta
           =B(z)-|z|^2/(2\delta)-2|x-z/2|^2/\delta
$$
在 $z$ 上取上确界，这里已换成加权坐标。于是任意光滑卷积后，$F$ 的 Hessian 正负两向均由 $(2/\delta)\operatorname{diag}(a_i I)$ 支配。

对两份相对熵分别用 $F$ 与 $-F$，先用上述光滑卷积再取极限。由[双号式 (1)](symmetric.md#结论)，
$$
    \nu^+ f+\nu^- g
     \le \nu^+ F-\nu^- F
     \le s^{-1}\big[D+C\Psi(8s/\delta)\big].
$$
取输运对偶并换参数即得 (1)。上式允许使用不同权重的加权坐标，不要求跨点二阶偏导逐项同号。

## 截掉极小半径的应用

取 $N\ge3$，令 $P$ 为可见空间内一个平面，$\ell_i=\log|\Pi_P\omega_i|$。在原图和度数、总边强有局部上界时有
$$
 \boxed{\qquad
  \inf E\sum_i a_i (|\ell_i^+-\ell_i^-|-\delta)_+
      \le C\left[
        \delta^{-1/2}W^{1/2}(DV)^{1/4}
                           +\big(\max_i a_i\big)D\right] .
      \qquad}                                                       \tag{2}
$$
事实上固定 $0<q\le1$，用 $\max(\ell_i,\log q)$ 作截断，其关于整份可见坐标的 Lipschitz 常数为 $1/q$。用 (1) 取容差 $q\delta$，得截断部分代价至多
$C\sqrt{DV}/(q^2\delta)$。对 $Y_i=(\log q-\ell_i)_+$，给出全部其它点后有
$E_\mu(e^{Y_i}-1\mid\omega_{\ne i})\le C q^2$，由二维投影在近零处的密度和局部边强上界得到。对 $q$ 接近一时只需 $E_\mu|\Pi_P\omega_i|^{-1}<\infty$ 的条件版本。令 $a_*=\max_i a_i$，用凸性再逐点消去，得
$$
         \log\mu e^{\sum_i(a_i/a_*)Y_i}
                                    \le C q^2 W/a_* .
$$
熵变分使两份尾代价合计至多 $a_*D+C q^2W$。平衡两项得 (2)。若平衡所需 $q>1$，直接按 $q=1$ 的尾代价上盖全部即可。

三维零磁化时，等权 $n$ 点的 $V\le C n^{5/3}$。故 $D=n^{o(1)}$、$\delta$ 固定时，(1) 的费用至多 $n^{5/6+o(1)}$，(2) 为 $n^{11/12+o(1)}$。这里已经同时改变所有自旋分量，但尚未得到对数长度超额只付 $n^{o(1)}$ 的目标。
