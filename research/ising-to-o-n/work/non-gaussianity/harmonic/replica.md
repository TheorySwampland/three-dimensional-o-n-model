# 任意固定阶的临界高斯报告

**研究推导，待复核。** 在[层压强](layer.md#层和空间)的条件下，三维最近邻零场单位球面，固定有限 $N\ge3$，偶周期磁化率端点先取周期热力学极限，W 及可积二荷纪录，处处用共同磁根及空间谱子列。以下 $m\ge2$ 是任意固定整数。令
$$
    \lambda=\frac1{m-1},\qquad c_m=\frac{m}{\sqrt{m-1}}.
$$
以首列 $v$ 的空间正交本征基写单层 $Y$，主模 $M=v^{\mathsf T}Y$。记标准高斯报告 $H=\sqrt\lambda\,Y+\xi$ 相对纯噪声的密度为
$$
        L_{\lambda,R}(H)=
          \mathbb E e^{\sqrt\lambda\langle H,Y\rangle
                                       -\lambda\|Y\|^2/2}.
$$
用 $w$ 表其它模式的独立标准高斯列，律为 $\gamma$。写
$$
 F_{m,R}(u,w)=
    e^{-c_m^2 |u|^2/(2m\tau)}L_{\lambda,R}(c_m vu/\eta+w),
        \qquad \tau=\eta^2 .
$$
当 $m=2$ 即为[极点报告](../onset/report.md#整份密度)。这里 $\lambda$ 是噪声精度的系数，随所求的矩阶而变。

## 强收敛

对 $du\,d\gamma(w)$ 有
$$
    \boxed{\qquad F_{m,R}(u,w)\ \longrightarrow\
         (1+\lambda)^{-N/2}\mathcal L(u)\,L_{\lambda,\perp}(w)
                               \qquad \text{于 }L^m ,
          \qquad}                                                   \tag{1}
$$
其中
$$
   L_{\lambda,\perp}(w)=
       \prod_{j\ge2}(1+\lambda\ell_j)^{-N/2}
       \exp\left\{\frac{\lambda\ell_j|w_j|^2}{2(1+\lambda\ell_j)}
                                                          \right\}.
$$
相对于 $F_{m,R}^m$ 归一化的联合报告律因此在总变差下趋于两份独立律。主模 $u$ 的密度正比于 $\mathcal L(u)^m$，余模 $w_j$ 相互独立、每色方差为 $(1+\lambda\ell_j)/(1-\ell_j)$。给定全部报告后独立取 $m$ 份原图后验，得到每对层之间以权 $1/(m-1)$ 连接实际竖边的模型。

事实上取[层压强公式 (1)](layer.md#压强)中的 $A_{ij}=\lambda$ 对 $i\ne j$，$L_{ij}=I$。$a_i=1/\sqrt m$，其余层特征值均为 $-\lambda$，故 $D_0(1)=(1+\lambda)^{-(m-1)N/2}$，且
$$
    D_1(1)=\prod_{j\ge2}
          \big[(1-\ell_j)(1+\lambda\ell_j)^{m-1}\big]^{-N/2}
                =\mathbb E_\gamma L_{\lambda,\perp}^m .
$$
余模无限积按前缀定义。有限乘积是鞅，$m$ 次矩由上式有界，因为 $\ell_2<1,\ \sum \ell_j^2<\infty$，故在 $L^m$ 收敛。直接作高斯积分，
$$
    \int F_{m,R}^m\,du\,d\gamma
       =(2\pi)^{N/2}(\eta/c_m)^N
           \mathbb E\exp\left\{\lambda\sum_{i<j}
                                             \langle Y_i,Y_j\rangle\right\}.
$$
每层自己的平方由报告密度中的补偿恰好扣除。将层压强代入，$I_a=(2\pi)^{-N/2}m^{N/2}\int\mathcal L(u)^m du$，于是得到 (1) 右端的 $m$ 次范数幂。

为得弱收敛，先用 $u$ 在紧集、只看有限个 $w_j$ 的有界连续测试。令 $t=u/\eta$。在 $F_{m,R}$ 上积掉未读模式的噪声，主模部分恰给
$$
               \exp\{t\cdot M-|t|^2/2-\lambda|M-t|^2/2\}.
$$
把第一项作为原图的实磁场，用[单层实场](../largefield/pressure.md#初始强场的重叠)，$M-t$ 趋于标准高斯，且与其余任意有限个模式的极限独立。末项至多一，极限均值 $(1+\lambda)^{-N/2}$。其余有限个噪声可先按 $\sqrt\lambda$ 乘对应磁场读数平移，再用于有界测试。单层配分留下 $l_R(t)\to\mathcal L(u)$，且 $l_R\le1$，故可对 $u$ 积分。由测试稠密及范数界得弱收敛，结合范数极限和一致凸性得 (1)。该结论是含主磁参数 $u$ 的整体收敛，并未将报告强度固定为一再取高阶幂。
