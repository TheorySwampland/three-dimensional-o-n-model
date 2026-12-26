# 删除少量弱报告的原格代价

三维自由 XY，取 $\beta_\chi$。$H$ 为固定形状的立方壳，格边与 $L$ 同阶。$E$ 表离 $H$ 至少 $cL$ 的内外两端真自旋，可任取其粗化。给定真自旋后，在 $H$ 上独立地读 $Y_i=\sqrt\lambda\,s_i+W_i$，$W_i$ 为二维标准高斯。这里不要求磁场收敛、标度律、柱曲率上界或二点下幂。以下为研究推导，待复核。

## 逐点而非体积均值

取 $1/2<b<3/4$ 使 $G(x)\lesssim(1+|x|)^{-2b}$，由[磁二点的严格幂](../../large-charge/magneticpower.md)存在。写 $\alpha=b/(1+b)$。若 $0<\theta<b$，$0\le\lambda\le1$，对任意逐点有界、Haar 均值零的实角函数 $f_i$ 有
$$
      \boxed{\quad
       \sup_{i\in H}\mathbb E|\mathbb E[f_i(s_i)\mid E,Y]|^2
               \lesssim L^{-2b}+L^{-2\alpha}+\lambda^\theta ,
              \qquad \sup_i\|f_i\|_\infty\le1 .
             \quad}                                                  \tag{1}
$$
这个逐点估计用到有隙两端的具体几何。按[反复使用块差 (6)](bootstrap.md#任意单点有界函数的迭代)，在同样形状的壳 $H'$、附加资料 $E'$ 上对全壳平均的上界为
$$
       C_\theta\big[L^{-2b}
         +(I(E':H')/|H'|)^\alpha+\lambda^\theta\big].
$$
其证明中的这一步不要求同文 (3) 的剂量限制。$I(E':H')$ 记 $E'$ 与 $H'$ 上真角表的互信息。取足够小的 $\rho>0$，将壳与内外端分别向各自所有边界扩张 $2\rho L$ 成 $H',E'$，仍保留正比例距离。$E'$ 取两端完整真角。由[扭转分片](layer.md#次线性熵)，$I(E':H')\le C L$。两端同时使用时先估内部一端与壳的互信息，再将外端与内端和壳的联合互信息上界相加即可。

固定 $i$，把原来的全组记录和被预测点同时平移 $h$，$|h|_\infty\le\rho L$。每一组平移的记录都可由**同一份** $E'$ 及覆盖 $H'$ 的同精度高斯表降级得到。由平移不变性，原式左侧对该 $i$ 的数值不变。条件期望的二阶范数对资料增加不减，故该数值不超过用大表预测 $f_i(s_{i+h})$ 的二阶矩。这对全部 $h$ 成立，在 $\asymp L^3$ 个位置平均，用体积估计得 (1)。此处可对每次应用将整张测试表都取为同一个 $f_i$。

## 固定及自选的薄集

写 $X_L=\sum_{Q_L} G$，$c_L\asymp X_L$。存在 $\xi,\sigma,\eta>0$，使
$$
       0\le\lambda=t/c_L,\qquad 0\le t\le L^\xi,\qquad
                       D\subset H,\qquad |D|\le L^{2+\sigma}
$$
时，有
$$
 \boxed{\quad
    \mathbb E D_{\rm KL}\!\left(
       \mathcal L(Y_D\mid E,Y_{H\setminus D})\ \middle\|\ \gamma_D\right)
             \le C L^{-\eta} .
         \quad}                                                      \tag{2}
$$
其中 $\gamma_D$ 是标准高斯积测度，$D$ 为预定位置。特别可删去报告两沿各 $L^{\sigma/2}$ 层。相同结论也适用于预定备选位置集 $D$ 中的任意自适应揭露，先给 $E,Y_{H\setminus D}$，每次只根据已有资料选取下一点或停下。比较模型给相同起始资料，其后按同一规则、每次只回答独立纯噪声。整张实际对话与比较对话的相对熵至多为 (2) 的右侧。这一推广只用资料处理，不允许备选位置遍及整个壳。

事实上单点任意先验 $\pi$ 下对纯噪声的相对熵至多 $C(\lambda|\pi s|^2+\lambda^2)$，见[单点展开 (1)](infrared.md#结果)。给完其它资料后逐点加回 $D$。每步的预测平方在平均下至多为全表的预测平方，因而 (1) 与链式公式给
$$
        C |D|\lambda\big(L^{-2b}+L^{-2\alpha}
                                       +\lambda^\theta+\lambda\big).
$$
由[全尺度易感率下界](../../os/reflection.md#所有尺度的幂次)，$\lambda\lesssim L^{-4/3+\xi}$。取 $1/2<\theta<b$。在 $\xi=\sigma=0$ 时，上述各项已具严格负幂，因为 $2\alpha>2/3$ 且 $4\theta/3>2/3$。取充分小的正 $\xi,\sigma$ 即得 (2)。

由 (2) 可把删区改成独立纯噪声，保留 $E$ 及其余全部报告，联合总变差至多 $C L^{-\eta/2}$。还直接有
$$
            I(E:Y_D\mid Y_{H\setminus D})\le C L^{-\eta}.            \tag{3}
$$
这个结论允许 $E$ 是内盒与远外端的联合真资料，不允许 $E$ 包含 $D$ 上的任意真角。

## 报告第一格层处的风险

另取 $A$ 为有隙的内端，$J$ 为 $H$ 的第一格层真角。取
$$
    R(Z)=\mathbb E\|\mathcal L(A\mid J)-\mathcal L(A\mid Z)\|_{\rm TV}
$$
用于从 $H$ 生成的任意资料。记 $Y'=Y_{H\setminus D}$。虽 $D$ 现在可以包含整个 $J$，仍有
$$
 \boxed{\quad
       |R(Y)-R(Y')|\le C L^{-\eta/2},\qquad
       0\le I(A:J\mid Y')-I(A:J\mid Y)\le C L^{-\eta}.
          \quad}                                                    \tag{4}
$$
第一项在同一先验和噪声上直接用三角不等式。两份内端后验之差的平均总变差由 (3) 取 $E=A$ 及 Pinsker 控制。第二项用 $A-J-(Y,Y')$，两条件信息之差恰为 (3)。这样保留的是真角边界对内端的预测作用，无须在 (2) 的联合律中把 $J$ 加进 $E$。
