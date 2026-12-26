# 大方片预测远层时的近等距

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY，$0<b<\beta_\chi$，$m=m_{\rm ax}(b)>0$，格距一。取[真实零横动量空间](../mass/patch.md#真实零横动量空间) $\mathscr H_0$，一步转移 $T$，单磁向量 $u$，整层点积 $H_n=\langle u,T^n u\rangle$，$a=\lim e^{mn}H_n$。写
$$
            v_n=T^n u/\sqrt{H_{2n}},\qquad
            v_\infty=\mathbf1_{\{e^{-m}\}}(T)u/\sqrt a .
$$
时间零边长 $r$ 的方片记为 $D_r$，普通荷一二阶片函数进入 $\mathscr H_0$ 的映射写作 $J_r$，令 $A_r=J_r/r$。则
$$
 \boxed{\begin{aligned}
       &\|A_r\|^2\le1+\eta,\qquad
           \eta=C\,\frac{1+\log(1+mr)}{mr}
                                      &&(mr\ge1,\ m\le1),\\
       &\|A_r^* v_n\|_2\ge1,\qquad
          \|A_r A_r^* v_n-v_n\|\le C'\sqrt{\eta}
                                      &&(n=1,2,\ldots,\infty).
 \end{aligned}}                                                            \tag{1}
$$
常数绝对。格点先送远层还是先加大片都允许。对任一 $n,l$，还有
$$
     |\langle A_r^* v_n,A_r^* v_l\rangle-\langle v_n,v_l\rangle|
                           \le 2\eta .                                     \tag{2}
$$
不需要任何柱界、真空流输入或可见磁假设。

## 先把平移和取稀

对普通荷一片函数 $F$，$\|F\|_2\le1$，横向平移协方差 $c(z)=\mathbb E[\bar F\tau_z F]$ 满足
$$
                      |c(z)|\le e^{-m(|z|_\infty-r)_+}
$$
由沿最大坐标读取[真实转移隙](../mass/threshold.md#谱的下限)。序列正定且绝对可和，故 Fourier 级数处处非负。对整数 $P>r$，只保留 $P$ 等分频率表中的零频一项，得
$$
          \|J_r F\|^2=\sum_z c(z)
                    \le P^2\sum_{k\in\mathbb Z^2} c(Pk)
                    \le P^2\left(1+\frac{8 e^{-m(P-r)}}{(1-e^{-mP})^2}\right).
$$
取 $P=r+\lceil m^{-1}\log(1+mr)\rceil$，即得 (1) 首行。直接对 $|z|_\infty\le r$ 逐项取模会多一个不能趋于一的常数。

[整面命中 (4)](../mass/patch.md#把平面命中读成一个强极限)对所有 $n$ 给第二行首式，极限时间按固定格距强收敛取得。故正算子 $B=(1+\eta)I-A_r A_r^*$ 满足 $\langle v_n,B v_n\rangle\le\eta$，$\|B\|\le1+\eta$。用 $B^2\le(1+\eta)B$ 得第二行末式，用 $B$ 的 Cauchy 得 (2)。这里的 $A_r^*v_n$ 就是把时间 $n$ 的整层磁和投至 $D_r$ 并除以 $r\sqrt{H_{2n}}$。

## 低能向量可以截成有界片

令 $R\to\infty$，$R m\to\mu>0$。取 $r=\lfloor KR\rfloor$，$K$ 固定足够大。设 $\psi_R$ 是零横动量单位向量，对某固定 $D<2\mu$ 有
$$
                     \|\mathbf1_{\{-R\log T>D\}}\psi_R\|\to0 .
$$
则 $|A_r^*\psi_R|^2$ 在普通层真律下一致可积。事实上[小概率支撑界 (4)](species.md#从上确界到单层二阶范数)的证明只用格点隙和窄带高矩，没有用该页后半的真空谱预算。把片边改为 $r$，常数可依赖 $K$。对 $Y=A_r^*\psi_R$，令 $F=Y\mathbf1_{\{|Y|>L\}}$。用 $\|A_r\|\le C$ 有 $\Pr(F\ne0)\le C/L^2$。$F$ 仍带荷一，
$$
       \|F\|_2^2=\langle\psi_R,A_r F\rangle
          \le \left(o_R(1)+o_L(1)\right)\|F\|_2
$$
按模理解右端，先送 $R$ 再送 $L$。有限个剩余格距各自截断即可。因而可以固定高度作径向截断，在普通二阶范数以及经 $A_r$ 回到零横动量后的范数中都只损失任意预定精度。由 (1)，这些结论对满足能量条件的 $v_{n_R}$ 适用。

特别地，若所有低于 $2\mu$ 的局部片都纳入联合极限，时间平移的单磁向量在很远时间取归一后留下的低能方向，不能仅存在于一个与所有这类角片脱离的辅助零横动量空间。将方向的个数读成实际质量壳重数，见[原子份额和质量壳重数](multiplicity.md)。
