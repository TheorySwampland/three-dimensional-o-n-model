# 双矢量传播的对数奇性和剩余三阶行列式

**研究推导，待复核。** 采用[双线分母及其真实奇块](pair-spectrum.md#实际奇块的可用条带)，$\mu>1$。只在零总平面动量讨论。实能量记 $z$，总粗时间频率为 $i d z$。记 $m=m_J$，当 $z\uparrow 2m$ 时令
$$
                   \delta=2m-z,\qquad
                   u=\log(1/\delta),\qquad v=1/u.
$$
本页只取 $\delta$ 充分小。右端以 $\delta$ 为自变量的函数有时也写成 $v$ 的函数，$v\downarrow0$ 对应阈值。

## 阈值处的秩三项

在 $\mathcal P$ 的相对坐标表示上，取[带权双线算子](pair-spectrum.md#低于二倍真质量的共同解析分母) $W$。令 $\mathcal T=\operatorname{Sym}^2\mathbb C^2$，给系数表以全部有序位置的二范数。存在实矩阵 $U_e,V_e:\mathcal T\to\mathcal P$，有
$$
            \boxed{\qquad W(z)=u\, U_e V_e^\mathsf T+R(z).\qquad}   \tag{1}
$$
对 $0\le\delta<\delta_0$，$R$ 一致有界且 $R(z)-R(2m)=O(\sqrt\delta)$。取 $v$ 的任意固定正阶导数，该差均为 $O_j(\exp(-1/(3v)))$，可延拓到 $v=0$ 为零。常数对充分弱电荷和聚点一致。转置按双线性理解。此处 $V_e$ 是矩阵，勿与[四次顶点](triple.md#要分开的系数)混淆。

具体取[奇协方差 (2)](pair-spectrum.md#实际奇块的可用条带)中的时间指数系数 $R_e(0)=L_e N_e^\mathsf T$。这是实的秩二矩阵，可取两份三行二列因子。设 $w$ 为[相对距离权](pair-coordinate.md#要保持的费用)，则
$$
     (U_e S)(r)=\sqrt{\frac{md}{4\pi}}\,w(r)L_e S L_e^\mathsf T,
     \qquad
     (V_e S)(r)=\sqrt{\frac{md}{4\pi}}\,w(r)N_e S N_e^\mathsf T .   \tag{2}
$$
以 $b(x)=(\exp x-1)/x$、$b(0)=1$ 记块时间均值，可选
$$
        (L_e)_i=\frac{\sqrt d\,b(-d)}{\sqrt2\,d}\, e_i+O(e^2),
        \qquad
        (N_e)_i=\frac{\sqrt d\,b(d)}{\sqrt2\,d}\, e_i+O(e^2)
                           \quad (i=0,1),                           \tag{3}
$$
$e_i$ 为三维键分量中两份空间方向。确实在[裸键协方差 (3)](coarse.md#键块的逆在更宽带中解析)的 $k=0$ 轴，留在 $i d$ 的自由项是 $b(-d)b(d)/(2d)$ 乘空间投影，归一按 $1-\exp(-d-i\theta)$ 计。实际系数差为 $O(e^2)$，可取前两列和左上二阶子矩阵的逆来分解，常数按 (3) 调整。

## 证明对数展开

在 $W$ 的相对坐标 Fourier 式中先取 $l=(k,\theta)$，只在小的实 $k$ 球内用[奇块展开 (2)](pair-spectrum.md#实际奇块的可用条带)，球外有固定余隙。两份奇块的时间频率为 $\theta+i d z/2$ 及 $-\theta+i d z/2$。设 $\sigma(k)=\exp[-d(\omega(k)-z/2)]$。两份都取极部时，积去 $\theta$ 给
$$
  \frac{\sigma(k)^{|r_2-s_2|}}{1-\sigma(k)^2}
                           R_e(k)\otimes R_e(-k),
                    \qquad \omega(k)=\sqrt{m^2+|k/d|^2}.
$$
这是两个几何级数的直接卷积。还需乘 $w(r)w(s)$ 及平面相位 $\exp(ik\cdot(r_\perp-s_\perp))$。至少一份取正则块时，所得核对 $\delta$ 在零附近解析且一致有界。若只有一份几何级数，另一份的时间 Fourier 系数指数下降，和式允许 $|\sigma(k)|$ 稍大于一，外部的固定指数权可吸收随 $|r_2-s_2|$ 的小指数代价。

在双极部的积分中将分子和相位换成 $R_e(0)\otimes R_e(0)$，将分母换成
$$
                              d\big(\delta+|k|^2/(m d^2)\big).
$$
在 $|\arg\delta|<\pi/4$，两分母均与 $|\delta|+|k|^2$ 同阶，彼此相差 $O((|\delta|+|k|^2)^2)$。按全部矩阵元绝对和计，去掉分母后的分子差（保留 $w$）为 $O(|k|+|\delta|)$。故替换的积分误差有有限极限，差为 $O(\sqrt{|\delta|})$。例如内盘 $|k|\le2\sqrt{|\delta|}$ 用 $C(1+1/|k|)$，外面用 $C|\delta|(|k|^{-3}+|k|^{-2}+1)$ 估计相对零点的改变量，后者由一次求导及分母界得到。

最后对半径固定为 $r_0$ 的小盘，
$$
          \int_{|k|\le r_0}
             \frac{d^2 k/(2\pi)^2}{d(\delta+|k|^2/(md^2))}
                 =\frac{md}{4\pi}\log(1/\delta)
                        +C_{m,d,r_0}+O(\delta).
$$
限制到对称槽后正得 (1)–(2)。在所用扇形的缩小圆上作 Cauchy，$\partial_\delta^j$ 误差至多 $C_j\delta^{1/2-j}$，再换 $v$ 即得所述任意固定阶导数。只需要这些扇形中的局部估计。

## 在阈值附近消去站槽

先设 $\mu\ne2$。记[真实基本块](pair-coordinate.md#真实偶探针的共同分母)中的 $\widetilde B$ 各块为 $B_{ij}$，缩写 $p=\mathcal P$。令
$$
          h(z)=H_+(0,i d z)-B_{++}(z),\qquad
          K(z)=B_{pp}(z)+ B_{p+}(z) h(z)^{-1} B_{+p}(z).
$$
因 $H_+$ 在阈值处自由极限非零，$h$ 在固定阈值邻域内可逆，$K=O(e^2)$，在该邻域内对 $z$ 的固定阶导数亦如此。双线分母对应 $I-W K$。由 (1) 将 $I-R K$ 取逆，剩余有限行列式为
$$
          \boxed{\quad
                f_e(v)=\det_{\mathcal T}\big(vI-C_e(v)\big),
              \qquad
       C_e(v)=V_e^\mathsf T K(I-RK)^{-1} U_e .
                   \quad}                                         \tag{4}
$$
严格说在 $v>0$，它与[有限盒分母 (3)](pair-spectrum.md#低于二倍真质量的共同解析分母)的零点及阶数相同。可将秩三项写成增加三个变量的分块算子，先消 $I-RK$ 或先消三个变量正给这两个核的等价性。为比较零点阶数，也可在两个消元中同时先留足够大的共同有限盒，盒外的 $I-WK$ 和 $I-RK$ 在所读正 $v$ 的小邻域都可逆，余下仅是有限矩阵的 Schur 补恒等式，所乘行列式因子都不为零。

$C_e(v)$ 以 $O(e^2)$ 的范数延拓到 $v=0$，$C_e(v)-C_e(0)$ 连同任意固定阶 $v$ 导数都是 $O_j(e^2 e^{-1/(3v)})$。因此在固定小的 $0<v<v_0$，
$$
                            f_e'''(v)=6+O(e^2).
$$
这里 $f_e(v)$ 在实轴为实，因为零总平面动量、虚总时间频率使所有原核都是实的。由 Rolle 定理，按重数计至多三个实零点。任一零点还必有 $v\le C e^2$，即
$$
                            0<2m-z\le\exp(-c/e^2).
$$
对 $z$ 远离这一阈值的低能段，已有[全中性谱的空段与轻标量](neutral-spectrum.md#结论)。由此合并[双矢量以下的秩上界与三维下界](pair-spectrum.md#结论)，得到当 $\mu>2$，整个偶部的阈下总重数恰三，且每个额外质量的结合能至多 $\exp(-c/e^2)$。当 $1<\mu<2$，去掉轻标量后总重数为二或三，同样有此上界。进一步判定见[阈值常数](pair-rate.md)。
