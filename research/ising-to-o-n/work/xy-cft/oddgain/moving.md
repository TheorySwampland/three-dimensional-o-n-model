# 自旋与距离倒数同阶时的严格应力余量

**研究推导，待复核。** 在[双标记的径向权](matrix.md)中令 $X=A\otimes A$，$A$ 为任意维三全对称实标量，记 $B_l(A;r)=B_l(X;r)$，$V_l(r)$ 为该文真空项。设 $\eta=1-r\downarrow0$，取偶数 $l$ 使 $\eta l\to k>0$。把 $A$ 归一到范数一。则
$$
 \boxed{\quad
    \liminf_{\eta\downarrow0}\frac{\eta^4}{2l+1}
                   \{ B_l(A;r)-V_l(r)\}
         \ \ge\ \frac{54}{\pi^2 C_T}\,
            \frac{k^4}{128}
            \int_0^\infty t^{-1} e^{-t-k^2/(4t)}\,dt>0 .
       \quad}                                                       \tag{1}
$$
同一基场内可以允许 $A$ 在单位球面上随 $\eta$ 改变。也可把真空项换成完整的三种断开乘积。若 $A$ 固定，且 $AA$ 与任一三以下的标量有非零配对，(1) 左边为正无穷。若三以下均无配对，且[驻定三点条件](paired.md)成立，(1) 取等。这是自旋 $l$ 上的指数权之和，不是逐个能级的支配。

## 把另一个通道拉到小球

使用[交比与对称两对](paired.md#中心对称变量)的 $z=4\rho/(1+\rho)^2$，$\rho=r e^{\mathrm i\theta}$，$u=\cos\theta$。在 $0\le u\le1$ 上置
$$
           w^2=1+r^2-2r u,\qquad W^2=1+r^2+2r u .
$$
由 $K(z)=K(1-z)$，$|1-z|=w^2/W^2$，得
$$
 F_X(r,u)=\frac{(4r)^6}{w^{12}}\sum_{\lambda,j} c_{\lambda,j}
          \left(\frac{w^2}{W^2}\right)^\lambda
                       P_j\!\left(\frac{2(1-r^2)^2}{w^2 W^2}-1\right).
                                                                    \tag{2}
$$
只在 $w$ 小时用此展开。按[低能带的分类](paired.md#零点单位点与无穷远)，到三为止，除真空及标量外只可能有 $c_{3,1}=c_{2,0}$ 及真应力 $c_{3,2}=27/(32\pi^2 C_T)$。其中 $c_{3,0}$ 现在也可非零。更高能量去掉式外 $w^{-12}$ 因子后，按正系数、正谱隙及固定小半径的一致界，余量为 $O(w^{6+\kappa})$，某个 $\kappa>0$。系数界对 $A$ 一致，因为固定场的维三空间有限维。离开小 $w$ 时所有外点分离，配对有界，在 (1) 中不贡献极限。真空项恰好为 $V_l$，若扣掉另两种断开项，它们在 $0\le u\le1$ 上有界，故同样可行。

## 放大角窗

取 $s=\sqrt{2r(1-u)}/\eta$，则 $w^2=\eta^2(1+s^2)$。对每个固定 $s$，
$$
          P_l(1-\eta^2 s^2/(2r))\ \longrightarrow\,
          J_0(ks)=\int_0^{2\pi} e^{\mathrm i k s\cos v}\frac{dv}{2\pi}.
$$
直接在 $P_l(\cos\theta)=\int(\cos\theta+\mathrm i\sin\theta\cos v)^l\,dv/(2\pi)$ 中取极限即可。因 $|P_l|\le1$，对每个 $\lambda\le3$ 的项可以用 $s(1+s^2)^{\lambda-6}$ 控制。高层余量先缩小 $\kappa$ 至小于一，再按同一积分估计送零。因此除去 $V_l$ 后，(1) 左侧的各低项在取极限前为
$$
 \frac{4^6}{2^{2\lambda}} c_{\lambda,j}\eta^{2\lambda-6}
          \left\{\int_0^\infty s J_0(ks)
               (1+s^2)^{\lambda-6}
                  P_j\!\left(\frac2{1+s^2}-1\right)ds+o(1)\right\}.
                                                                    \tag{3}
$$
误差在大括号中，故即使 $A$ 变化也能分辨非负的主项。能量三自旋一的整项可与能量二的标量合并，它的系数相同，幂次多二。

令 $q=k^2/4,\ D_m=\int_0^\infty t^m e^{-t-q/t}\,dt$。代入 Gamma 积分并作二维高斯 Fourier 变换，
$$
     I_n:=\int_0^\infty s J_0(ks)(1+s^2)^{-n}\,ds
                 =\frac{D_{n-2}}{2\Gamma(n)}>0,\qquad n>1 .
$$
积分交换可先按绝对值用 $|J_0|\le1$。故所有标量主项均严格为正。对自旋二、$\lambda=3$，(3) 内的积分为
$$
        I_3-6I_4+6I_5=\tfrac18(D_3-4D_2+2D_1)
                          =\tfrac18 q^2 D_{-1}.
$$
最后一步用分部积分 $D_{m+1}=(m+1)D_m+qD_{m-1}$。代入定标即得 (1)。特别地，这个自旋二贡献在 $k\to0$ 时趋零，所以固定自旋的[首标量次项](matrix.md#首中性夹乘矩阵)不能直接给出本页应力项。
