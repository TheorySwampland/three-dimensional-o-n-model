# 大费用必须出现在几乎所有位置

**研究推导，待复核。** 使用[一次截断](window.md)的固定报告盒 $D$ 和远处磁窗 $f$。所读的是**同一份** $D$ 内单色报告。以下允许在整个计算之前任意挑选检验系数，甚至只取一个点，不改变报告区域。

写 $n=|D|,\ b=b_R,\ g=g_R,\ q=b/g,\ X=X_R\asymp n g$。存在 $c>0$，使对 $0<t_0\le c/X$，记
$$
        Z_i(t_0)=\int_{t_0}^\infty
              \mathbb E\frac{|\widehat{R_iY_i}|^2}{\widehat I_i}
                                     \frac{dt}{t^2}.
$$
则有
$$
    \boxed{\quad
          \frac1n\sum_{i\in D}
             \frac{n b^2}{ b X(t_0 X)^2+Z_i(t_0)}
                                  \ \le\ C\delta .
             \quad}                                                \tag{1}
$$
因此取 $t_0=c\min(1,\sqrt q)/X$，至多 $C(1+L)\delta$ 比例的位置有 $Z_i(t_0)\le L n b^2$。例如 W 下任取 $L=o(1/\delta)$，该比例趋零。这里对每点先取期望，未要求某份共同报告上的逐点下界。与只要求位置算术平均发散相比，(1) 不允许少量位置单独承担所需的发散。

## 控制一行向另一行的转移

仍用[初始矩阵](window.md#让初始矩阵多一项)中的 $C^i,L,P,H$。置
$$
            E_{jk}=\left(\frac R{1\vee |j-k|_\infty}\right)^\rho
                        \qquad(j,k\in D).
$$
常数可依赖固定宏观几何。有
$$
         0\le C^i_{jk}\lesssim g E_{jk},\qquad
         |H_{jk}|\lesssim g E_{jk},\qquad
                   P_{ij}\lesssim b E_{ij}.                         \tag{2}
$$
第二、三项同[盒上的范数](moment.md#一只盒上的范数)。第一项须使上界与 $i$ 无关。由非负实配对，
$$
     \mathbb E[X_iX_fY_jY_k]
        \le \left\langle z_i z_j\bar z_f\bar z_k\right\rangle
        \lesssim G_{if}G_{jk}+G_{ik}G_{jf}.
$$
左边恰是复色词两种配对中的一种，$z=(X+\mathrm iY)/\sqrt2$。交换 $j,k$ 再取小者。用 $G_{if},G_{jf},G_{kf}\asymp\sqrt g$，而 $|j-i|,|k-i|$ 至少一个不小于 $|j-k|/2$，可得 (2)。另有 $\sum_k E_{jk}^2\lesssim n$。

任取确定 $d_i\ge0$，用 $\operatorname{diag}d$ 代替[一次截断](window.md)中 $K(t_0)$ 的单位阵，即
$$
      K_0=\operatorname{diag}d-t_0\operatorname{sym}L(K_0),
         \qquad L_0=L(K_0).
$$
有 $\|L_0\|_2\lesssim b\sqrt n\|d\|_2$，由 (2) 先得 $L(\operatorname{diag}d)_{ij}=d_i P_{ij}$ 的界再吸收。检验分子需要一次范数界，具体为
$$
      |\langle H,\operatorname{sym}L_0\rangle|
                                 \lesssim b X\sum_i d_i ,
                                                                    \tag{3}
$$
其中内积对所有格点对求和。事实上记 $A=\operatorname{sym}L$ 为矩阵空间上的线性算子。对 $|B_{jk}|\le g E_{jk}$，逐行右乘 $C^i$ 的对偶及 (2) 给
$$
       |(A^*B)_{ij}|\lesssim g^2\sum_k E_{ik}E_{kj}
                          \lesssim g X\lesssim g X E_{ij}.
$$
故 $(1+t_0A^*)^{-1}H$ 仍逐项受 $C g E_{ij}$ 控制。拿它同 $A(\operatorname{diag}d)$ 配对即得 (3)。用 $H_{ii}=-\mathbb E I_i/N$，对 $c$ 取小有
$|\langle H,K_0\rangle|\gtrsim b\sum_i d_i$。

在[低剂量消去](window.md#低剂量消去)的展开中，首个差 $y_i^i-(PO)_i$ 乘 $d_i$，第二项的左矩阵改成 $K_0-\operatorname{diag}d$，其余不变。故到 $t_0$ 的费用至多 $C b X(t_0X)^2 \|d\|_2^2$。余下时间只将 $\operatorname{diag}d$ 保持到任意大的 $S$ 后线性降到零。由[确定矩阵试验 (1)](dual.md#确定矩阵试验)得
$$
      b^2\left(\sum_i d_i\right)^2
                    \lesssim\delta\sum_i d_i^2
                         [bX(t_0X)^2+Z_i(t_0)].
$$
把各 $d_i$ 取成方括号的倒数，即为 (1)。

## 条件 Ising 量的逐行结论

在[静态检验](sign.md)上置
$$
          \mathcal L_i=
             \frac1n\sum_{j\in D}
                   \mathbb E\left[
                       w_i (S_{ij}/g)^2\log_+(w_i S_{ij}/g)\right].
$$
给定 $L\ge0$，令 $\epsilon$ 是 $\mathcal L_i\le L$ 的位置比例。则
$$
         \boxed{\qquad \epsilon\le
             C(1+L)\frac{\delta}{q^2}\left(1+\log(1/\epsilon)\right)
                 \qquad(\epsilon>0).\qquad}                        \tag{4}
$$
所以只要 $\delta/q^2\to0$，就要求几乎所有行的条件二点量变大。

确实取这些位置为 $D'$，$t_*=c/X$。在[静态检验 (3)](sign.md#由零场二点比较全部残留剂量)中只求和 $i\in D'$，并用 $|D'|$ 代替外层的 $n$。对 $s\le t_*$ 估计不变，后段划分阈值改为 $w_i S_{ij}\le\epsilon g\sqrt{s/t_*}$。阈值前的部分仍至多 $2g/t_*$，因为
$\sum_{i\in D',j\in D} M_{ij}(s)\le n/s$。阈值后的对数长度至多多出 $2\log(1/\epsilon)$。又对 $i\in D'$，$n^{-1}\sum_j\mathbb E[w_i(S_{ij}/g)^2]\lesssim1+L$。故
$$
         |D'|^{-1}\sum_{i\in D'} Z_i(t_*)\lesssim
                 n g^2(1+L)(1+\log(1/\epsilon)).
$$
用 $d=\mathbf1_{D'}$ 代回上节的平方估计即得 (4)。
