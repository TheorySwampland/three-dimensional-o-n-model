# 每个固定有限分量数的全维整数极限

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$，在偶周期磁化率端点先取周期热力学极限。假设 W 和可积二荷纪录。沿用[固定总次数](full.md)的共同子列、$W_k,Z_k,B_k(m),C_{k,m}$ 及分组系数 $C_{\mathbf m}$。本页用[虚边界的频率估计](frequency.md)给所有分量数的径向局部极限。

## 结论

对 $1\le k\le N$ 任取分块 $\sum_i k_i=k$，$k_i\ge1$，取 $2\tau m_i\to s_i>0$，$m=\sum_i m_i,\ s=\sum_i s_i$。有
$$
        \boxed{\quad C_{k,m},\,C_{\mathbf m}
                   \longrightarrow D_*^k \mathcal L(\sqrt s)^2 .\quad}
                                                                    \tag{1}
$$
$D_*=\prod_{j\ge2}(1-\ell_j^2)^{-1/2}$，$\mathcal L$ 为单层磁根剖面。若每块用一根实轴或一个平面，各块按[逐组读法](multi.md)保留实际端点，实轴全打乱，平面按起、终两列分别打乱。写 $L_{\mathbf m}$ 为共表桥在 $\mathcal P_m$ 下所得的密度，$G_{\mathbf m}$ 为[独立初图普通桥](independent.md)同样打乱的密度，参考律 $\sigma$ 是各槽按 $\pi$ 独立抽取。则
$$
       \boxed{\qquad \mathbb E_\sigma|L_{\mathbf m}-G_{\mathbf m}|^2
                                            \longrightarrow0 .\qquad}
                                                                    \tag{2}
$$
可以用尽全部颜色。若未用完，可再加 $j$ 条共表桥，只读旧块，$\tau j$ 也在固定正紧区间。此时 (2) 仍以同一个 $G_{\mathbf m}$ 逼近。以上结论对各 $\tau m_i$ 所在的固定正紧区间一致。

## 远离零处的径向频率

在本节都只看前 $k$ 轴，沿用[该维度的记号](frequency.md#只对部分颜色耦合)，因而
$$
         x=\eta \overline M\in\mathbb R^k,\qquad
         \tau W_k=|x|^2+\tau \mathcal C,\qquad
         A(z,\xi)=\eta^k\mathbb E e^{W_k-z\mathcal C+\mathrm i \xi\cdot x}.
$$
任取 $\chi\in C_c^\infty(\mathbb R^k\setminus\{0\})$，令
$$
        T_R(t)=\eta^k \mathbb E e^{W_k+\mathrm i t\tau W_k}\chi(x).
$$
存在 $c_1>0$ 使任一固定 $p<\infty$ 都有
$$
          |T_R(t)|\lesssim_p(1+|t|)^{-p}
                                      \qquad(|t|\le c_1/\tau).      \tag{3}
$$
只需 $|t|\ge1$。写 $f_t(x)=e^{\mathrm i t|x|^2}\chi(x)$，用傅里叶反演，
$$
       T_R(t)=(2\pi)^{-k}\int
            \widehat f_t(\xi) A(-\mathrm i\tau t,-\xi)\,d\xi .
$$
取 $0<a<b$ 使 $\chi$ 支在 $a\le|x|\le b$。除去 $a|t|\le|\xi|\le4b|t|$，相位 $t|x|^2+\xi\cdot x$ 的梯度模至少为 $c_{a,b}(|t|+|\xi|)$，在支撑邻域成立。以梯度除以其模平方作分部积分，给任意固定 $l$ 的界
$|\widehat f_t(\xi)|\lesssim_l(|t|+|\xi|)^{-l}$。在该区间内用 $|\widehat f_t|\le\|\chi\|_1$，再用[虚边界 (1)](frequency.md#结论)取 $D=1/a$、幂次 $p+k+1$，并令 $4 b c_1\le c_*$。两部分合计即得 (3)。

## 一个总次数

取 $2\tau m\to s>0$，$\rho_m(t)=\tau^{-1}\mathbf1_{t>0} e^{-t/\tau}(t/\tau)^{2m}/(2m)!$。用[正负两半的因子](integer.md#二次型的一根大特征值)得
$$
     \frac{\eta^k}{2\tau}\mathbb E\frac{W_k^{2m}}{(2m)!}
                            =\eta^k\mathbb E e^{W_k}\rho_m(\tau W_k).
$$
取 $\chi$ 在 $|x|^2$ 靠近 $s$ 时为一，支撑仍远离零。右边乘入 $\chi(x)$ 只损失 $o(1)$，因为 $\rho_m$ 在远离 $s$ 时指数小，处处为 $O(\tau^{-1/2})$，而在 $e^{W_k}$ 律下，$\tau \mathcal C$ 有[任意固定阶同幂界](frequency.md#只对部分颜色耦合)。故
$$
     \frac{\eta^k}{2\tau}\mathbb E\frac{W_k^{2m}}{(2m)!}
        =\frac1{2\pi}\int_{\mathbb R}
                   (1+\mathrm i t\tau)^{-2m-1}T_R(t)\,dt+o(1).
$$
在 $|t|>c_1/\tau$，仅用 $|T_R|\lesssim1$ 和
$(1+\tau^2 t^2)^{-m-1/2}$ 即有指数小积分。在其余区间由 (3) 支配。逐点极限为 $e^{-\mathrm i t s}$ 乘
$$
             (2\pi)^{-k/2}D_*^k
                \int_{\mathbb R^k}
                    e^{\mathrm i t|x|^2}\chi(x)\mathcal L(x)^2\,dx .
$$
这里 $x$ 的弱极限和总质量取自[部分颜色压强 (2)](catalog.md#归一常数与平方)。因此一次反演给出
$$
     \frac{\eta^k}{2\tau}\mathbb E\frac{W_k^{2m}}{(2m)!}
            \longrightarrow
             (2\pi)^{-k/2}D_*^k
              \frac{\pi^{k/2}s^{k/2-1}}{\Gamma(k/2)}
                  \mathcal L(\sqrt s)^2 .
$$
由 $\eta^k B_k(m)/(2\tau)\to 2^{-k/2}s^{k/2-1}/\Gamma(k/2)$ 就是 (1) 的单块结论。

## 转回分块与端点

[分块转移 (3)](full.md#固定总次数后转移)只用了任意阶同幂误差和旋转换元，直接给 (1) 的另一项。接下去不再需要三、四分量的两块反序。确实，[端点平方公式 (5)](full.md#两种颜色块中的小块)是有限图等式，给 $\|L_{\mathbf m}\|_{L^2(\sigma)}^2\to D_*^k$。固定有限前缀的内积仍由[实磁窗鞍点](multi.md#同时移动多根磁窗)决定，只需在该处去掉未读轴的测试。按[平方逼近的最后步骤](full.md#两种颜色块中的小块)得 (2)。有追加时把它列为一根新的实轴，再按 $\sigma$ 积去，条件期望不增加二次均值。
