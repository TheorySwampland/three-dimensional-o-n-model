# 单侧三次标量与平面预测的乘积

**研究推导待复核。** 在[反号配对](seam.md)的设置下，不要求 W 或零伸缩响应。用同页的 $X,\vartheta,F,G,H_i^+$，写 $\Pi=E[\,\cdot\mid X]$，$h_i=\Pi H_i^+$，$h=(h_i)_{1\le i\le m}$。$Z_t=Z(x,t)$ 为三次实标量初级，记号 $t$ 带符号。

## 同号上界

若 $\psi$ 是有限维实空间上的二次连续可微函数，函数和前两阶导数增长至多为固定多项式，则对充分大的 $p$ 和某个 $\gamma>0$，在固定有界的切向片内，对充分小的 $|t|>0$ 有
$$
   \boxed{\quad
    \big|\langle Z_t F\,(\vartheta G)\,\psi(h)\rangle\big|
          \le C |t|^{-1+\gamma}\|F\|_p\|G\|_p .
   \quad}                                                         \tag{1}
$$
常数依赖支撑余量、$Z$ 及上述增长界，且至多按各 $\|H_i^+\|_p$ 的多项式增长。对 $\psi(h)=\prod_i h_i$ 可将常数写成 $C\prod_i\|H_i^+\|_p$。同样有
$$
      \int_{0<|t|<s}\int_{\mathbb R^2}
              |\langle Z_t F\,(\vartheta G)\,\psi(h)\rangle|\,d^2x\,dt
          \le C s^\gamma\|F\|_p\|G\|_p.                            \tag{2}
$$
取一批二阶收敛、上述高矩及支撑余量一致的输入，可将极限换进贴面带的积分。这里的绝对值都取在期望之外。

## 一次补偿

先令 $t>0$、$F=G=1$。对每个小 $r$，把每个 $h_i$ 换成[方孔外预测](seam.md#去掉一只方孔) $h_{i,r}$，写 $h_r=(h_{i,r})$。对某个 $b>2,\ \kappa>0$ 有
$$
               \|h_r-h\|_b\le C r^{1+\kappa} .
$$
其余所需固定高矩有一致上界，因为只对原变量取条件期望。可先定 $b,\kappa$，再增大输入矩阶。定义
$$
 \begin{aligned}
 Q_r&=\psi(h_r)+\sum_i (\vartheta H_i^+-h_{i,r})\partial_i\psi(h_r),
       &L_r&=\langle Z_t Q_r\rangle .
 \end{aligned}
$$
取 $r_0=32t$。将 $Z_t$ 用半径 $t/4$ 的正侧球面芽代表读出。由给定整面芽后两侧独立，在 $L_{r_0}$ 中可把每一枚 $\vartheta H_i^+$ 换成 $h_i$。Taylor 公式和 Hölder 给
$$
            |\langle Z_t\psi(h)\rangle-L_{r_0}|
                         \le C t^{-3} r_0^{2+2\kappa} .             \tag{3}
$$
这里两个差用 $b$ 阶，余下因子包括球面代表用固定高矩。只因 $2/b<1$ 才能保留两个差的完整增益。

对 $r\ge r_0$ 到某个小常数为止，沿线段 $v=(1-u)h_r+u h_{2r}$ 从 $u=0$ 走到 $u=1$。有
$$
       L_{2r}-L_r=
         \int_0^1\sum_{i,j}\left\langle
               Z_t\,(\vartheta H_i^+-v_i)
                \partial_{ij}\psi(v)(h_{j,2r}-h_{j,r})
                                  \right\rangle du .              \tag{4}
$$
在 (4) 内，除 $Z_t$ 外所有读数都在距 $(x,0)$ 至少 $r/8$ 处。**先**把 $Z_t$ 换为半径 $r/32$ 的球面代表 $U_r$，任一固定高矩范数至多 $C_p r^{-3}$。此时 $U_r$ 允许同时读两侧。**再**拆
$$
                \vartheta H_i^+-v_i=(\vartheta H_i^+-h_i)+(h_i-v_i).
$$
后一项配上 $h_{j,2r}-h_{j,r}$ 给 $C r^{-3}r^{2+2\kappa}$。前一项用[给定整面后再补远资料 (5)–(6)](seam.md#整面给定后补一份远资料)的等价形式
$$
       |\langle U(B-\Pi B) H\rangle|
          \le C_{\epsilon,D}r^{1-\epsilon}
                      \|U\|_p\|B\|_p\|H\|_{b'},\qquad b'>2 .      \tag{5}
$$
这里 $U$ 支在半径 $r$ 小球，$B$ 仅读远资料，$H$ 仅读 $X$。确切地，把左式写成
$\langle(E[U\mid X,Y]-E[U\mid X])BH\rangle$，$Y$ 为远资料。于是可直接用所引的变差和截断证明，无须 $\Pi U$ 仍局部。取 $2<b'<b$，$B=\vartheta H_i^+$，
$H=\partial_{ij}\psi(v)(h_{j,2r}-h_{j,r})$，有 $\|H\|_{b'}\le C r^{1+\kappa}$。故
$$
                        |L_{2r}-L_r|
                           \le C_\epsilon r^{-1+\kappa-\epsilon}.
$$
允许先把 $\kappa$ 减到小于一，再取 $0<\epsilon<\kappa$。末项有固定余量而有界，沿二倍半径求和并用 (3) 即得 (1) 在 $F=G=1$ 时的结论。

## 加入远端及换极限

对正 $t$ 仍先用不跨面的球面代表。由两侧条件独立，
$$
 \langle Z_t F\,(\vartheta G)\psi(h)\rangle
   =\langle (Z_t-Z_{-t})F\,(\vartheta G)\psi(h)\rangle
        +\langle Z_t\,(\Pi F)(\Pi G)\psi(h)\rangle .               \tag{6}
$$
首项用[反号配对 (1)](seam.md#结论)，末项把 $\Pi F,\Pi G$ 也列入预测，用上节。负 $t$ 由反射。对 $F,G$ 先归一处理，再恢复它们的一次齐次性。对乘积型 $\psi$ 同理得各因子乘积界。按[两片反演](seam.md#逐层计费)得 (2)。离开零面后用二阶逼近、高矩插值和固定半径代表，贴面处用 (2) 取一致的尾，即得换极限。

特别在[零伸缩响应](moment.md#零伸缩响应时只剩一次矩)下，普通互离磁窗词 $F,G$ 使两侧积分之和为零。(1)–(2) 表明加入平面乘子时两侧积分在贴面处仍然存在。它们没有证明加入乘子后总和仍为零，也没有将中面乘法认同为一份普通正侧制备。
