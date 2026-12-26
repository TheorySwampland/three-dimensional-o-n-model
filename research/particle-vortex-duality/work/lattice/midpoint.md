# 把点对移到中点后分开两条留数

**研究定理，推导待复核。** 取[全部有序单侧真空的横向系数](transverse.md#结论) $\lambda$，[真实单位磁通的 Maxwell 留数](photon.md#结论) $w$。固定非零 $b\in\mathcal P$。取 $e_0$ 为时间，$e_1$ 为空间轴，$P(\omega)=\omega_0\omega_1$。将[二阶球谐的探针对](quadrupole.md#结论)改为
$$
        Y_s=\mathsf m_{-b}((s/2)e_1)\,\mathsf m_b(-(s/2)e_1),
                          \qquad s>0.
$$
在下式的远处探测端，另可用任意非零 $c\in\mathcal P$，
$$
       C_{c,s}(X)=
            a_c^{-1}\lim_{L\to\infty}
                    \langle\mathsf m_c(X)\mathsf m_{-c}(Ln)Y_s\rangle
                               -a_c S_b(s).
$$
先送远处的反荷，方向 $n$ 任取。

## 结论

以下球面积分均用面积测度。两份极限存在并随 $s>0$ 实解析，
$$
 \begin{aligned}
 d^\circ_{c,b}(s)
   &=\lim_{R\to\infty} R^3\int_{S^2}P(\omega)
       \left[\partial_0 C_{c,s}(R\omega)
                   -\frac{c a_c}{c_e^2 w}
                             \langle J_0(R\omega)Y_s\rangle\right]d\omega,\\
 l_{c,b}(s)&=\lim_{R\to\infty} R\int_{S^2} C_{c,s}(R\omega)\,d\omega .
 \end{aligned}                                                       \tag{1}
$$
有
$$
 \boxed{\begin{aligned}
       \frac{d^\circ_{c,b}(s)}{c a_c}
                         &\text{ 与 }c\text{ 无关},\\
       \lim_{s\to\infty}\frac{d^\circ_{c,b}(s)}{s c a_c}
                    &=-\frac{b a_b^2}{5}
                                   \left(\lambda-\frac1{c_e^2 w}\right),\\
       \lim_{s\to\infty} l_{c,b}(s)
                    &=2 a_b\,\Gamma(\mathcal L_c,\mathcal L_b).
 \end{aligned}}                                                       \tag{2}
$$
因而

* 对任一非零 $c,b\in\mathcal P$，$d^\circ_{c,b}$ 恒零当且仅当 $\lambda=1/(c_e^2 w)$，此时所有这样的 $d^\circ$ 同时恒零。
* 对 $c=b$，$l_{b,b}$ 恒零当且仅当 $\Gamma(\mathcal L_b,\mathcal L_b)=0$。

每一项检验均可只要求对一列不同的、在正半轴内部有聚点的间距为零。尤其可把远处探测端和小盒内的点对同时限为有平台的最小正荷来判横向等号。两项均在这一荷取等时给该荷总刚度等号。其它荷的纵向是否同时取等未由该单荷检验得到。

## 球谐选择的反号部分

按[中心相位公式](shifted.md#中心酉元的相位)，$C_{c,s}(X)=\langle F_{-c}(X) Y_s\rangle$。以 $z=s e_1/2$，有 $Y_s=A_b(z)A_{-b}(-z)$。将 $Y_s$ 分成反号奇偶两项。绕时间轴转动 $\pi$ 恰将其两端交换。第零分量及 $\partial_0$ 不变，只有 $P$ 反号。因此第一行积分只读反号奇部，第二行只读偶部。再用共同反号对称，在第一行可以把 $F_{-c}$ 换成 $-i\mathcal T_c$，第二行换成 $\mathcal L_c$。

取[球谐投影 (3)](quadrupole.md#质量零部分选出的球谐)，对第一行用二次球谐，对第二行用常数球谐，得到 (1) 的存在性和实解析性。常数球谐在质量零部分的径向式用 $p_0=1$。因第一端已去真空，未出现常量项。

对任意正高度 $\tau$ 的单点，令
$$
       v_c^{\rm odd}(\tau)=[i\mathcal T_c(\tau,0)] .
$$
注意复内积在左端共轭。反射 $F_{-c}$ 得 $F_c$，故第一行的 $-i\mathcal T_c$ 在左端准备中读的是这里的 $+i\mathcal T_c$。

对任意横向标号的有限线性组合，取 $\Pi_{\rm lc}=\mathbf1_{\{H=|P|>0\}}$ 的反射范数平方，就是对应的留数型除以 $8\pi\tau$，由[单点径向谱与极化](photon.md#从严格投影到余项)。所以由横向秩一性，
$$
        \frac{\Pi_{\rm lc}v_c^{\rm odd}(\tau)}{c a_c}
                              \quad\text{与 }c\text{ 无关}.
$$
同样对从这些向量中正交扣除一枚磁通空间后的部分，公共向量的平方范数为 $(\lambda-1/(c_e^2w))/(8\pi\tau)$。在负时间图，[对点腿求导并扣除磁通](witness.md#为什么检验一份固定开球就够)于该质量片正是对左侧的此正交余项作用 $H$，因为实偶部与磁通正交。故在该图中第一行的质量零奇核除以 $c a_c$ 后与 $c$ 无关，取等时为零。逐质量球外延拓和 (1) 得 (2) 首式及取等时的消失。纵向留数为零时，第二行的 $c=b$ 准备在零质量片上为零，故 $l_{b,b}$ 恒零。

## 两端分开

记 $G(X)=1/(4\pi |X|)$。展开
$$
     Y_s=a_b^2+
           a_b(F_b(z)+F_{-b}(-z))+F_b(z)F_{-b}(-z).
$$
在第一行奇核的质量零部分，线性项的贡献为
$$
     c a_c\, b a_b^2\left(\lambda-\frac1{c_e^2w}\right)
                     \partial_0\left(G(X-z)-G(X+z)\right) .
$$
这是因为两点的首项各取横向耦合 $cb\,a_c a_b\lambda$ 及其相反数，磁通两项则由[单荷平均场 (3)](photon.md#一枚磁通与远处的反荷)取同一对导数。二阶球谐矩由[偶极系数 (5)](quadrupole.md#一对点拉开以后的系数)为括号前总系数乘 $-s/5$。第二行的质量零线性项则为
$$
       a_b\,\Gamma(\mathcal L_c,\mathcal L_b)
                            \left(G(X-z)+G(X+z)\right).
$$
其常数球谐极限为 $2a_b\Gamma(\mathcal L_c,\mathcal L_b)$。

在半径 $C s$ 的球上取质量零项，$C$ 充分大固定。按[双点余项估计](quadrupole.md#一对点拉开以后的系数)，含两份中心化因子的端点范数为 $o(s^{-1/2})$。第一行外端为 $O(s^{-3/2})$，第二行为 $O(s^{-1/2})$。乘对应球谐系数的归一后，贡献分别为 $o(s)$ 及 $o(1)$。这证明 (2) 其余两式及两项判据的逆向。
