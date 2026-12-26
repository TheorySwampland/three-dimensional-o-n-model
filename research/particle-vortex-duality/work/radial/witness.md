# 一枚局部换荷收缩与 Gaussian 真空不相容的定量估计

**研究引理，待复核。** 接[局部荷的质量截断](../critical/weyl.md#质量截断仍是楔区的实向量)。这里只在真空中假设真实酉群有 Gaussian 极限。带荷一侧用一枚局部有界算子，不要求所有磁点有重构，也不预设该收缩来自极限点场。容许真空流有零质量原子。

## 输入和结论

在一列物理理论中，能量和实时间坐标已经重标。$\Omega_i$ 为真空，$H_i\ge|\mathbf P_i|$，以 $W_i(f)=\exp(i\overline{j_i(f)})$ 表实流测试的酉群。$f$ 总取实紧支 Gevrey 测试，阶数在一和二之间。设一切有限乘积的**真空**矩趋于[Gaussian 的 Weyl 矩 (3)](uniform.md#真空四阶取等时)。记单腿为 $\psi_f$，质量算子为 $\mathfrak m$，取[真空流质量测度](../critical/crossing.md#只看一枚正动量)的零质量原子 $w\ge0$。真空流守恒、Lorentz 协变，有[单腿的楔质量截断](../critical/weyl.md#质量截断仍是楔区的实向量)。这些单腿性质只用真空的正质量表示，欧氏二次接触项不贡献。

取一只直立楔 $W_*$，其中含开小双锥 $O$ 及其闭包。令 $C_i$ 为范数至多一的算子，平移协变地作支撑在 $O$ 的局部算子使用。假定
$$
 \sup_i\|H_i C_i\Omega_i\|<\infty,\qquad
 W_i(s f_0) C_i=e^{i b s} C_i W_i(s f_0)
                         \quad(s\in\mathbb R,\ b\ne0).
\tag{1}
$$
这里 $f_0=(g(t)\chi(x),0,0)$，$\int g=1$，$\chi$ 在内区为一，$f_0$ 支在 $W_*$ 内，$g,\chi$ 符合[覆盖荷的条件](../lattice/ward.md#结论)。此外 $C_i$ 与任何严格类空于 $O$ 的实流酉群对易。只用这一相对局域性，不用两枚收缩之间的交换。假定单位向量 $\xi_i$ 在该楔内的每个流酉群代数的投影 $P$ 上满足
$$
                           \|P\xi_i\|^2\le D\|P\Omega_i\|.
\tag{2}
$$
则有
$$
 \boxed{\quad
   \limsup_i |(\xi_i,C_i\Omega_i)|\le
        (2+\sqrt{2D}) \exp\left(-\frac{b^2}{64 V}\right),
    \qquad V=\|\mathbf1_{\{\mathfrak m=0\}}\psi_{f_0}\|^2 .
         \quad}
\tag{3}
$$
$V=0$ 时右边读零。若将 $g,\chi$ 在同一中心按比例 $h$ 收缩，仍取 $\int g=1$，则 $V=c_{g,\chi}\, w h$。这由质量零单腿平面积分
$$
          V=w\int_{\mathbb R^2}
                  \frac{|k|}{2}|\widehat g(|k|)\widehat\chi(k)|^2
                                 \frac{d^2 k}{(2\pi)^2}
$$
直接换元，常数取未收缩的窗。

## 从真空向量传到一枚收缩

先取实现左端上极限的子列，再固定一个自由超滤取极限。具体只需在各理论的有界向量列上以各项内积的这个极限作半内积，除去零向量再完备。任何一致有界算子列给出有界算子。记去掉下标者为这些向量和算子。不要求所有向量上的平移都有强连续性。

有如下传递。若 $A_l$ 是有限个真实流酉群之积的有限线性组合，所用测试的支撑都在一只固定直立楔 $W$ 中，各理论内范数对 $i,l$ 一致有界，则
$$
                \|A_l\Omega\|\to0
                    \quad\Longrightarrow\quad
                        \|A_l C\Omega\|\to0 .
\tag{4}
$$
也允许两组测试分别在 $W_1,W_2$ 内，只要有一非空开集的平移 $z$ 使 $O+z$ 与两楔都严格类空。

令 $\mathcal K$ 为 $U(z)C\Omega$ 的闭张成，$U$ 是逐理论平移。由 (1) 及谱锥，$z\mapsto U(z)C\Omega$ 在范数下连续，故 $\mathcal K$ 上平移强连续且谱在闭未来锥。为证后项，取 Fourier 支撑在谱锥外的 Schwartz 核对平移作积分，各项为零，按共同连续模和一致范数界以有限和逼近即可在极限交换积分。在 $\mathcal K$ 内，任一非空时空开集的平移向量已稠密。若与之正交，沿三根线性无关的未来类时方向依次用上半平面连续零边值的唯一性，相应矩阵元处处为零。现在对前述开集中的 $z$，有
$$
                    \|A_l U(z) C\Omega\|
                        \le\|A_l\Omega\|\to0 ,
$$
因为 $U(z) C\Omega$ 可写为同时平移了支撑的收缩作用真空。取稠密和一致有界性即得 (4)。这一段仅对向量 $C\Omega$ 要求平移的谱条件。

令 $\mathcal L$ 为任意有限流酉群乘积作用在 $\Omega$ 或 $C\Omega$ 上的闭张成。若有限个流酉群之和或积在 Gaussian 真空上有某个算子恒等式，该式在 $\mathcal L$ 上成立。确实把差乘上任一固定流词，所得真空平方范数由输入为零。取一只足够大的楔包含所有这些有限支撑，对常值序列用 (4)，得到乘积在 $C\Omega$ 上亦为零。稠密性给结论。尤其 Weyl 关系在 $\mathcal L$ 上成立。

## 楔上的质量投影

对一只直立楔 $W$，令 $K(W)$ 为支在 $W$ 的实测试给出的 $\psi_f$ 的闭实线性包。紧支 Gevrey 测试在开楔内以通常光滑测试拓扑稠密。若 $\psi_{f_l}\to\eta\in K(W)$，各 $f_l$ 均取在此楔内，则 $W(f_l)$ 在 $\mathcal L$ 上强收敛到酉元，记为 $\mathcal W_W(\eta)$。确实真空上有 Gaussian 的范数收敛，乘任何固定流词后亦然。在 $C\Omega$ 端则将固定流词和 $W$ 包入一只同向的更大楔，对两逼近的差用 (4) 即得。伴随同理。

若两楔空间法向不反向，两个相反楔的交可容纳 $O$ 的开集平移，对同一个 $\eta$ 可用 (4) 的两楔版本比较两份逼近。右乘固定流词时先把两楔各自扩大到含该固定支撑，余量仍然存在。因而两极限相同。特别，对任意有界实 Borel 函数 $a$，由[单腿的楔质量截断](../critical/weyl.md#质量截断仍是楔区的实向量)，
$$
                W_a(f)=\mathcal W_W(a(\mathfrak m)\psi_f)
$$
可在任意含 $f$ 支撑的楔内构造，两个反向楔可经第三个法向过渡。有限个这种酉元相乘时，可以统一放入一个大楔，再按强极限作 Weyl 乘法。特别相加的各单腿向量两两质量正交时没有 Weyl 相位。

取 $a_\epsilon(m)=\mathbf1_{m\ge\epsilon}$。由守恒，按[将荷移到外区](../critical/weyl.md#把局部电荷移到外区)，
$$
         a_\epsilon(\mathfrak m)\psi_{f_0}
            =\big(a_\epsilon(\mathfrak m)/\mathfrak m^2\big)
                          \psi_{(g\Delta\chi,\,g'\nabla\chi)} .
$$
右边的测试可以分成有限个小 Gevrey 片，每片都能放入与 $O$ 严格类空的楔。逐片用这些楔内的测试逼近，有限乘积在每次逼近都和 $C$ 对易。按 Weyl 乘法补回标量相位并取强极限，有
$$
                W_{a_\epsilon}(s f_0) C\Omega
                                  = C W_{a_\epsilon}(s f_0)\Omega .
$$
这里只在 $\mathcal L$ 上取两边所需的强极限，不需 $C\mathcal L\subset\mathcal L$。在 $W_*$ 中送 $\epsilon\downarrow0$，得到正质量部分的恒等式。再和 (1) 合用，令 $W_0$ 表零质量投影，得
$$
                    W_0(s f_0) C\Omega=e^{i b s} C W_0(s f_0)\Omega .
\tag{5}
$$
确实 $W_0(s f_0)=W(s f_0) W_{\mathbf1_{m>0}}(-s f_0)$。这里 (1) 是有界算子的原等式，仍在超滤空间处处成立，所以可以把 $C$ 移到 $W(s f_0)$ 外。

## 只在真空和旁侧向量上切荷

取实光滑 $0\le\chi_0\le1$，在 $[-2|b|/5,2|b|/5]$ 恒为一，在 $[-|b|/2,|b|/2]$ 外为零。设 $\chi_0(t)=\int h(s)e^{ist}ds$，$h$ 为 Schwartz 核。用 $W_*$ 内的实测试 $f_l$ 逼近 $\mathbf1_{\{\mathfrak m=0\}}\psi_{f_0}$，并置
$$
              D_{i,l}=\chi_0(j_i(f_l)).
$$
在 $\mathcal L$ 中，先沿超滤再送 $l\to\infty$，这些算子作用在 $C\Omega$ 上的极限为
$$
       \int h(s) W_0(s f_0) C\Omega\,ds
                         = C\int h(s)e^{i b s}W_0(s f_0)\Omega\,ds .
\tag{6}
$$
给出积分说明。固定 $l$ 时 $s\mapsto W(s f_l)$ 在 $\mathcal L$ 强连续，真空端由 Gaussian 范数，乘固定流词仍然如此，$C\Omega$ 端用 (4)。要和实际积分交换超滤，只需各理论下对 $C_i\Omega_i$ 的谱测度在超滤意义紧。对支在 $W_*$ 的任一固定 $f_l$，$\Omega_i$ 上的谱律弱收敛到一维 Gaussian，故 $\sup_{|s|\le\delta}\|(W_i(s f_l)-I)\Omega_i\|$ 先取上极限再送 $\delta\downarrow0$ 得零。由 (4) 对任意随 $\delta,i$ 选取的参数做同样的有界算子列，$C_i\Omega_i$ 上也得到此结论。这里 (4) 的证明对各 $i$ 可取不同酉群，只要支撑仍在同一楔内即可。于是可在 $s$ 的紧段以有限和一致逼近，用 $\|h\|_1$ 尾补回无穷远。这就把实际积分传到 $\mathcal L$。随后对 $l$ 用强极限及有界收敛，得 (6)。

式 (6) 的范数至多 $\mathbb P(|G|\ge |b|/2)^{1/2}$，$G$ 为实中心方差 $V$ 的 Gaussian。对未被 $D_{i,l}$ 保留的部分，用 (2) 取
$$
                 P=\mathbf1_{\{|j_i(f_l)|>2|b|/5\}} .
$$
故
$$
   |(\xi_i,(1-D_{i,l})C_i\Omega_i)|
        \le \|P\xi_i\|\le \sqrt D\,\|P\Omega_i\|^{1/2}.
$$
先取真空单测试律的极限，再送 $l$，得上界 $\sqrt D\,\mathbb P(|G|\ge 2|b|/5)^{1/4}$。两个阈值都是连续点。相加后用通常 Gaussian 尾界即得 (3)。此步没有要求 $\xi$ 自己是由真空与 $C\Omega$ 生成的向量。
