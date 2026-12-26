# 低动量二次系数严格为正

**研究推导，待复核。** 取[粗面比较](coarse.md)中固定 $\kappa,d$ 后充分弱的耦合，使用相同反项和任一允许层族的任一连续聚点。写 $b=c_e^2=e^2/(4\pi^2)$。则[动量展开 (5)](momentum.md#实解析性与低动量展开)中的二次系数满足

$$
\boxed{\qquad c(\kappa,d)\, b d^2\le \chi\le b d^2/m^2,\qquad c(\kappa,d)>0 .\qquad} \tag{1}
$$

这里 $m>0$ 为[共同的无量纲隙下界](family.md#共同结论)。还可将[时间切片 (3)](slice.md#谱与质量) 中线性谱率的上界取为 $C(\kappa,d)/d$，**不依赖 $\ell$**。不主张 $d\downarrow0$ 时这些常数可统一。

## 有限个面上的下界

设 $v$ 为粗格有限支撑面测试。对 $(z,\mu\nu)$ 令 $i$ 为剩余轴，$\sigma_i=(1,-1,1)_i$。置 $\tau(u)=(1-|u-1|)_+$，

$$
h_{z,\mu\nu}(x)=
\sigma_i e_i d^{-3/2}
\tau(x_\mu/d-z_\mu)\tau(x_\nu/d-z_\nu)
\mathbf1_{[0,1)}(x_i/d-z_i),\qquad h_v=\sum_{z,\mu<\nu}v_{z,\mu\nu}h_{z,\mu\nu}.
$$

给定 $v$，存在 $\ell_0(v)$，使 $\ell\ge\ell_0(v)$ 时

$$
Q(h_v,h_v)\ge c_* b\|D^*v\|_2^2,\qquad c_*=\frac{1-e^{-1/2}}{\Lambda}. \tag{2}
$$

$\Lambda$ 为[末层实 Hessian 的上界](coarse.md#末层的输入)。若 $D^*v=0$，结论平凡。否则令 $s=\sqrt{\Lambda}/\|D^*v\|_2$。对大环面上每个平移，$\langle v_z,DG\rangle$ 的方差至少是 $\|D^*v\|_2^2/\Lambda$。在[粗面比较 (1)](coarse.md#陈述)中取 $f(u)=1-\cos(su)$，得

$$
\mathbb E_{\rm fine}[1-\cos(s\langle v,X\rangle)]
\ge \tfrac12(1-e^{-1/2})
$$

于所有充分大 $\ell$ 成立，故 $\mathbb E_{\rm fine}\langle v,X\rangle^2\ge c_*\|D^*v\|_2^2$。由[一般方向的面平均公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtForm.lean#L125-L136)，$(z,\mu\nu)$ 面的系数与[共同帐篷窗](family.md#共同的实测试)只差坐标置换与平移。等价地，将逐次块偏移展开成 $5$ 进位，每根面内轴上的净偏移是两个独立的 $\{0,\ldots,5^N-1\}$ 指标之和，法向只有一个指标。重复共同帐篷窗的 $L^2$ 逼近，有限个面相加即得 (2)。

特别取 $v$ 为原点的一枚 $(0,1)$ 面，则 $\|D^*v\|_2^2=4$。所以[切片证明](slice.md#谱与质量)中可把 $c_1$ 取成 $4c_*$，有 $M_J\le M_\psi\le 1/(3c_*d)$。这一步用实际模型中的末层估计，单有非零线性态并不提供这样的共同上界。

## 由一轴扩展到窄带

记 $M=m/d$。由[法向切片的谱公式](momentum.md#二次界)，固定空间动量 $p_0,p_1$，$\Sigma_{22}(p_0,p_1,p_2)$ 在 $p_2=0$ 取最大值。确实 (3) 右端对 $\omega^2$ 不增，在空间动量上用波包逼近点值即可。又由[轴向表示](momentum.md#轴向截面)，$\Sigma_{22}(p_0,0,0)\le\chi p_0^2$。关于 $p_1$ 是偶函数，[解析估计](momentum.md#实解析性与低动量展开)给实轴上一致二阶导数界 $C b/M^2$，故

$$
0\le\Sigma_{22}(p)\le \chi p_0^2+C b M^{-2}p_1^2 . \tag{3}
$$

这里不能直接用原点展开控制任意 $p_0,p_2$。特别是帐篷窗在时间方向有跳跃，第 (3) 式恰好不收时间导数代价。

## 平滑叠加

取正整数 $R$，$w_l=(1-|l|/R)_+$，只在 $z=le_1$ 的 $(0,1)$ 面上放 $v_{z,01}=w_l$。记 $S_R=\sum_l w_l^2$，有 $S_R\ge R/2$。每个面在第二坐标方向有两条只属于本面而不属于其它入选面的键，故 $\|D^*v\|_2^2\ge2S_R$。对应测试的唯一非零分量为

$$
(h_v)_2=d^{-3/2}\tau(x_0/d)g_R(x_1/d)\mathbf1_{[0,d)}(x_2),\qquad
g_R(u)=\sum_l w_l\tau(u-l).
$$

$g_R$ 是各 $w_l$ 在 $l+1$ 处的线性插值，$\int g_R^2\le S_R$，$\int(g_R')^2=\sum_l(w_{l+1}-w_l)^2=2/R$。因而

$$
\|\partial_0 h_v\|_2^2\le 2S_R/d^2,\qquad
\|\partial_1 h_v\|_2^2=4/(3Rd^2).
$$

合并 (2)–(3) 得

$$
2c_* b S_R\le 2\chi S_R/d^2+4C b/(3Rm^2).
$$

先固定 $R=R(\kappa,d)$ 充分大，使末项不超过 $c_* b S_R$，再取 $\ell\ge\ell_0(v)$。这给 (1) 中 $c=c_*/2$。未在固定 $\ell$ 下将 (2) 套给任意增长的支撑。上界直接由[动量展开](momentum.md#实解析性与低动量展开)得到。
