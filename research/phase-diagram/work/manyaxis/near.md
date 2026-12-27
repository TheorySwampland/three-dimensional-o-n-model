# 两份全分量改权的对数长度超额至多为磁窗标准差乘对数幂

**研究推导，待复核。** 使用[对数奇性压强](radial.md#结论)和[输运势的二阶插值](huber.md#在任意一对输运势之间留出二阶导数)。有限铁磁零场，$N\ge3$，点的总边强及度数有上界。固定平面 $P$，在 $S$ 上读 $\ell_i=\log|\Pi_P\omega_i|$。取 $n=|S|$，$L=\log(en)$，真实磁窗 $X=\sum_{i\in S}T_i$ 用 $P$ 外的一根轴，$\Psi(h)=\log\mu e^{hX}$，$V=\mu X^2$。

## 结论

对任意 $\nu^\pm$，记 $D=D(\nu^+\Vert\mu)+D(\nu^-\Vert\mu)$。对 $0<\delta\le1$，
$$
 \boxed{\begin{aligned}
    \inf E\sum_{i\in S} (|\ell_i^+-\ell_i^-|-\delta)_+
        &\le C(1+D)
            +\frac{C L^2}{\delta}\inf_{0<h\le1}\frac{D+\Psi(h)}h\\
        &\le C(1+D)+\frac{C L^2}{\delta}\big(\sqrt{D V}+D\big).
 \end{aligned}}                                                     \tag{1}
$$
允许先按投影律计算相对熵，提升回原表后使用。特别三维最近邻零磁化点，任意 $n$ 点的两份事件各有质量至少 $e^{-n^{o(1)}}$，固定 $\delta>0$，两份事件之间的最小**双向**超额至多 $n^{5/6+o(1)}$。这将[仅用截断的 $11/12$](huber.md#截掉极小半径的应用)改成和普通欧氏容差相同的 $5/6$。若 $S$ 极稀疏以致真实磁窗方差只有 $n^{1+o(1)}$，则此处指数为 $1/2$。均未达到 $n^{o(1)}$。

## 插值和尾项

令 $\epsilon=(4en)^{-2}$，先读
$$
                   \ell_i^\epsilon
                      =\tfrac12\log(|\Pi_P\omega_i|^2+\epsilon^2).
$$
在这份实数表上按[二阶插值](huber.md#在任意一对输运势之间留出二阶导数)取光滑逼近后的共同测试 $f$，可取每点 Lipschitz 常数至多一、Hessian 算子范数至多 $2/\delta$，减常数后在所用范围有 $|f|\le C n L$。于是 $F(z)=f(\ell^\epsilon)$ 满足[压强式 (1)](radial.md#结论)的全部导数界，因每处映射的一、二阶导数分别至多 $C/(t_i+\epsilon)$、$C/(t_i+\epsilon)^2$，$t_i=|\Pi_P z_i|$。对两份改权用相反符号的熵变分，光滑逼近后由输运对偶，截断表的超额至多
$$
                \frac{C L^2}{\delta}
                     \inf_{0<h\le1}\frac{D+\Psi(h)}h .
$$
确实可取压强式参数 $s=c'\delta h/L^2$，$c'$ 固定足够小。

写 $Y_i=\ell_i^\epsilon-\ell_i\ge0$。给定其余全部自旋，$t_i$ 在 $0<t_i<1/2$ 的密度至多 $C t_i$，故
$$
          E_\mu(e^{Y_i}-1\mid\omega_{\ne i})
                \le C \epsilon^2\log(e/\epsilon).
$$
用 $\sqrt{1+\epsilon^2/t_i^2}-1
 \le\min(\epsilon/t_i,\epsilon^2/(2t_i^2))$ 分段即得。逐点消去后 $\log\mu e^{\sum_i Y_i}\le C$，两份尾按熵变分支付 $D+C$。在任一耦合上，实际绝对差的超额都不超过平滑表的超额加两份尾。最后用 $\Psi(h)\le h^2 V/2$，取 $h=\min(1,\sqrt{D/V})$，得 (1)。三维原态的推论用[真实点值红外界](../../../ising-to-o-n/work/continuity/maximal.md)，每行在 $n$ 个点上至多 $C n^{2/3}$。
