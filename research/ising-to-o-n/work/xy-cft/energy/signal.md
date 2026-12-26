# 矩形环通量在真空上的非退化性

**研究推导，待复核。** 用[移动矩形环](ward.md)的非高斯复返磁子列与条件，不需要压强余项有界。$A=(A_0,A_1,A_2)$ 为真实内三元组，$A_v=v\cdot A$，$v\in\mathbb R^3$。记格点真空 $\Omega_R$，物理总能量 $\mathsf H=RH$，物理主支动量 $\mathsf P=R P_{\rm lat}$，$P_M=\mathbf1_{\mathsf H\le M}$。

## 结论

对任意固定整数 $m\ge1,\ l\ge0$ 及任意 $\lambda>0$，
$$
 \boxed{\qquad
    \liminf_R\,
    \inf_{\substack{|v|=1\\ |a_j|=1,\ a_j\in\mathbb R^2}}
       \left\|P_{\lambda R}(1+\mathsf H)^{-l}
                   \prod_{j=1}^m(a_j\cdot\mathsf P)\,
                                   A_v\Omega_R\right\|>0 .
                   \qquad}                                         \tag{1}
$$
当 $m=1$ 时，向量除一份相位外可换成任一[矩形环代表](ring.md)的
$\sum_{i=1,2;\,\nu=0,1,2}(a_1)_i v_\nu J_{i\nu,R}\Omega_R$。任一动量因子可换成 $\mathsf H$，或换成 $\mathsf H+w\cdot\mathsf P$，$|w|\le1-\epsilon$，下界可依赖 $\epsilon>0$。这是[全低能谱锥](../modular/vector.md)的直接推论，在原式先把 $\lambda$ 缩小即可。

在 (1) 中，$(1+\mathsf H)^{-l}$ 甚至可以换成
$$
                 \exp(-b\mathsf H^\sigma),
                           \qquad b>0,\quad 0<\sigma<1               \tag{2}
$$
的任一固定选择。若另有 $p=\mathcal P_R$ 有界，(1) 的 $P_{\lambda R}$ 可以换成 $P_M$，其中物理带顶 $M$ 固定充分大。

## 取三对磁窗

在 $U$ 中取一个中心 $x$ 及一枚足够小的开矩形。第二组中心选在 $\overline W$ 之外。存在固定三对[平滑磁酉](ward.md#磁测量) $X_b,Y_b$，前者可在 $x$ 邻域实现，后者在相应的远端邻域实现，而且实线性映射
$$
     v\longmapsto
     \left(\langle\Omega,\,i[v\cdot T,X_b] Y_b\Omega\rangle
                                           \right)_{b=1}^3           \tag{3}
$$
为单射。$T$ 为磁平移生成元。

确实，[二点质量表示](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)中非接触部分为正 Yukawa 叠加，复返磁场的这一部分非零。因而单分量二点的径向函数 $C(r)$ 在每个 $r>0$ 有 $C'(r)<0$。在类空间隔 $(u,y)$，磁 Wightman 两点等于
$C(\sqrt{|y|^2-u^2})$，由时间解析延拓或 Lorentz 不变性得到。取三份相对位移
$$
                   (0,D e_1),\qquad (0,D e_2),\qquad (u_0,D e_1)
$$
其中 $D$ 充分大，$u_0$ 非零而充分小。三个一阶导数向量线性无关。用第一色实紧支磁窗逼近各点，再对每个窗做一份短 Gevrey 概率时间平均，核阶可取 $1/\nu$，$\sigma<\nu<1$。各中心和支撑满足[双锥的局部实现](radius.md#局部实现)，卷积后方向矩阵仍可逆。

最后将这些磁窗换成对应场乘 $i\epsilon$ 的指数后再取所需的时间平均。(3) 除以 $-\epsilon^2$ 后趋于原方向矩阵。这是因为
$$
            \frac{(e^{i\epsilon\phi(f)}-1)\Omega}{i\epsilon}
                                      \ \to\ \phi(f)\Omega ,
$$
且时间平均将这一收敛提升到 $T$ 的图范数，直接用总时间的 Fourier 乘子和谱锥。常数项与一次项均因 $T\Omega=0$ 而消去。故可固定一份小 $\epsilon$。保持 (3) 的测试有限，也可每份同时多选一个严格外移的平移位置。

## 真空测试的能量尾

写 $Z_{b,R}=X_{b,R}Y_{b,R}$，按[真实磁测量](ward.md#磁测量)选择。则有
$$
        \|e^{b_0\mathsf H^\sigma} Z_{b,R}\Omega_R\|
          +\|e^{b_0\mathsf H^\sigma} Z_{b,R}^*\Omega_R\|\le C_{b_0}
                                         \qquad (b_0>0).             \tag{4}
$$

原格转移窗可预先取得足够窄，使两次乘积在真空输入上所用的全部时间都只见 $h_*$ 的恒等区。每枚平均取 $j$ 次能量交换，时间参数分部积分给上界 $C^{j+1}(j!)^{1/\nu}$，因为原格转移窗的 Fourier 一阶范数一致。用乘积公式及 $\mathsf H\Omega_R=0$，得 (4) 中未加权向量的每阶能量范数也有该界。对大能量 $E$ 取 $j\asymp c E^\nu$，得到 $C e^{-c'E^\nu}$ 的带外范数尾，从而 (4)。

## 共同平移差分

令 $\mathcal T_k=\operatorname{Ad}e^{ik\cdot P_{\rm lat}}$ 为整格平移。对 $j=1,\ldots,m$，取 $k_j$ 为最接近 $R L_j a_j$ 的格点，$L_j=3^j L$，$L$ 固定充分大，使每个非空子和的位置平移均将三对测试的两个矩形送至 $\overline W$ 之外。这里正负及方向任意，最大的长度支配此前全部长度。由[两端的作用 (3)](ward.md#两端的作用)，
$$
  \left\langle\Omega_R,
        i\left[\prod_{j=1}^m(1-\mathcal T_{k_j})A_v,Z_{b,R}\right]
                    \Omega_R\right\rangle
         =
     \langle\Omega,i[v\cdot T,X_b]Y_b\Omega\rangle+o(1) .             \tag{5}
$$
确实，每一非空子和的测试均在对应移动后的外部，由严格余量得到零作用。所用常数可在全部 $a_j$ 上共用，因外部允许任意联合算子。原位测试有一枚在内。对三个坐标取线性组合，误差对实单位 $v$ 一致。

(5) 右端至少一个 $b$ 的模有统一正常数下界。因空间平移固定真空，左端交换子两项均由 (4) 与下列范数控制，
$$
       \left\|e^{-b_0\mathsf H^\sigma}
                \prod_{j=1}^m(1-e^{i(k_j/R)\cdot\mathsf P})
                                                  A_v\Omega_R\right\|.
$$
可先限到任意 $P_{\lambda R}$，余项用 $\|A_v\|\le C R$ 即趋零。由 $|1-e^{iu}|\le |u|$，此范数至多为
$$
       \left(\prod_j L_j\right)
       \left\|P_{\lambda R}e^{-b_0\mathsf H^\sigma}
                       \prod_j (a_j\cdot\mathsf P)A_v\Omega_R\right\|
                           + C R^{-1}\|A_v\Omega_R\|+o(1).
$$
实际 $\lambda$ 可先缩小，在该带内用 $|\mathsf P|\le 2\mathsf H$，故舍入误差中的 $\mathsf H^m$ 由指数权吸收。由[全空间能量界 (3)](constant.md#结论)，$\|A_v\Omega_R\|\le C p$，而 $p=o(R)$。得到 (2) 版下界，从而也得 (1)。若下极限不成立，先沿失效子列取任意超滤再在其中选测试的真实代表，以上推导给出矛盾。

最后，在 $M<\mathsf H\le\lambda R$ 的部分，上述加权向量的范数至多 $C p e^{-b_0 M^\sigma/2}$。因此只取
$$
                 M=C_\sigma(1+\log p)^{1/\sigma}
$$
的物理带就能保留正常数下界，$C_\sigma$ 取充分大。这包括 $p$ 有界时固定的物理带，也包括无条件的任意严格高于一次的对数幂带。

这些下界是矩形环**整体**的真空信号，不蕴含该信号可分为点状剪切算子的积分，亦未给出四磁腿系数的严格正性。
