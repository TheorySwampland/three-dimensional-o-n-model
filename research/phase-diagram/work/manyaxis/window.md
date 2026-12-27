# 任意不超过分量数减一的有限点组有相对熵比较

**研究推导，待复核。** 用[单隐轴的双号压强](symmetric.md)及[按点先平滑再取熵](single.md#先平滑每一个单点)。取任意有限铁磁单位球面零场图，固定 $N\ge2$，点的总边强及度数有界。以下不要求点组连通、相邻或彼此等距，组内测试可以是旋转不变的纯标量。

## 结论

取若干非空点组 $B$，每组大小至多 $b\le N-1$，每点属于至多 $l$ 组。给点组确定非负权 $u_B$。定义矩阵及其加权上谱
$$
 \begin{aligned}
    H_{BC}
       &= \mathbf1_{\{B=C\}}+
          \sum_{i\in B^+,\ j\in C^+}G_{ij},\qquad
              G_{ij}=\mu(\omega_i\cdot\omega_j),\\
    \rho&=\|\operatorname{diag}(\sqrt u)H
                        \operatorname{diag}(\sqrt u)\|_{\rm op},
 \end{aligned}
$$
其中 $B^+$ 是 $B$ 连同所有直接邻点。则任意 $\nu$ 满足
$$
      \boxed{\qquad
          \sum_B u_B D(\nu_B\Vert\mu_B)
                         \le C\rho\,D(\nu\Vert\mu).
               \qquad}                                            \tag{1}
$$
$C$ 只读前述局部上界、$N,b,l$。同样有 [Brascamp–Lieb 的乘积形式](single.md#结论)，第 $B$ 项可取 $L^{C\rho/u_B}(\mu_B)$。对三维最近邻、$m_*(\beta)=0$，令 $n$ 为组数，$u_B=1$，则在原全格态及充分大偶周期有
$$
                  \sum_B D(\nu_B\Vert\mu_B)
                              \le C n^{2/3} D(\nu\Vert\mu).         \tag{2}
$$
这包括 $N\ge3$ 的任意一批度数有界的**真实两点联合律**，不只是给定两点积上的均值。对 (2) 用[点值红外界](../../../ising-to-o-n/work/continuity/maximal.md)及最大行和，因每个 $B^+$ 的大小和各格点被覆盖的重数有界。全格传递可先用固定有限组上的乘积形式再用熵对偶。

## 每组外部只有至多 $b$ 个实向量场

给出每组外部的全部自旋。其内部核记为 $P_B$。取任意 $\mu_B h_B=0,\ \mu_B h_B^2\le1$，令 $F_B=P_B h_B$。有
$$
 \boxed{\qquad
     \log\mu\exp\left(\sum_B c_B F_B\right)
                       \le C\sum_{B,C}|c_B c_C|H_{BC}
       \qquad(c_B\in\mathbb R).
       \qquad}                                                      \tag{3}
$$
具体地，给组内点编号 $r=1,\ldots,b$，不足用空位补零。$F_B$ 只通过
$$
             p_{B,r}=\sum_{j\notin B} J_{i_r j}\omega_j
$$
这 $b$ 个向量依赖外图。作为这些向量的函数，在所有实际可能值的稍大固定邻域上，它的任意固定阶导数均一致有界。确实组内指数作用有界，$h_B$ 相对乘积球面的一阶绝对矩有界，对场微分时只多有界坐标及归一化项。用共同的光滑紧支撑截断延拓到 $(\mathbb R^N)^b$。Fourier 反演给
$$
             F_B=\int q_B(\xi)
              \exp\left(\mathrm i\sum_r \xi_r\cdot p_{B,r}\right)\,d\xi ,
       \qquad |q_B(\xi)|\le C_A(1+|\xi|)^{-A}
$$
对每个固定 $A$ 一致。把每个指数减去其 $\mu$ 均值，积分不变。

固定 $\xi$。存在一个共同单位轴 $T$ 与所有 $\xi_r$ 正交，**所有组同时使用这一根轴**。于是实部和虚部都只读此轴之外的投影。对系数模至多 $|c_B|$ 的这些三角项作和，梯度及 Hessian 满足[双号压强](symmetric.md#结论)的假设，取
$$
                a_j=C(1+|\xi|)^2\sum_{B:\ j\in B^+}|c_B| .
$$
一阶直接估计。二阶将同一组的线性形式平方用有界个相关点的平方和上盖。故用 $\mu(\sum a_j T_j)^2=N^{-1}\sum_{jk}a_j a_k G_{jk}$，得该和的中心化次高斯参数至多
$C(1+|\xi|)^4\sum |c_B c_C|H_{BC}$。用公共的 $(1+|\xi|)^{-A}$ 包络提取 $q_B$，对每个 $p\ge2$ 作 $L^p$ 三角式并积分，即得
$$
         \left\|\sum_B c_B F_B\right\|_p
               \le C\sqrt{p\sum_{B,C}|c_B c_C|H_{BC}} .
$$
$A>Nb+3$ 足够。与独立副本作差再按偶次矩展开，得到 (3)。正交轴可对每个 $\xi$ 分别选取，无需同时把角坐标作为积分参数。

## 对全体改权的应用

令 $\nu_B^*=E_\nu P_B$。给组族着色，使同色的组互不相交且无普通边互连，颜色数按 $b,l$ 及度数有上界。给出同色组以外的全体自旋后，$\mu$ 在该组族上为乘积。按[单点平滑 (5)](single.md#先平滑每一个单点)，
$$
                    \sum_B D(\nu_B\Vert\nu_B^*)\le C D(\nu\Vert\mu).
$$
令 $d_B=\|d\nu_B^*/d\mu_B-1\|_2$，取 $h_B$ 为此密度差除以 $d_B$，零值时略去。将 $c_B=u_B d_B$ 代入 (3) 再作共同参数的熵优化，得
$$
                        \sum_B u_B d_B^2\le C \rho D(\nu\Vert\mu).
$$
因为 $\max u_B\le\rho$，用
$D(\nu_B\Vert\mu_B)\le2D(\nu_B\Vert\nu_B^*)+d_B^2$
即得 (1)。

## 已钉组和多次抽取

对任意固定 $k$ 个已钉点，用 $\lambda$ 表其余点条件律。在没有被钉的组上用 $\lambda_B$ 作参考，有
$$
              \sum_B u_B D(\nu_B\Vert\lambda_B)
                              \le C(1+k)\rho D(\nu\Vert\lambda).
                                                                    \tag{4}
$$
与已钉点相邻的至多 $C k$ 个组直接用数据处理。其余组仍可进行相同 Fourier 分解，外场不含已钉自旋。把 (3) 通过不超过 $e^{Ck}$ 的密度比传给 $\lambda$，然后在 $\lambda$ 下重新中心化，代价只在方差参数中乘 $1+k$，见[给钉表后的次高斯估计](successive.md#逐份钉表的相对比较)。每个 $h_B$ 的 $\lambda_B$ 二阶范数换成 $\mu_B$ 的仍只付固定常数。若少量组与已钉点相交，只读其余未钉自旋，也按数据处理计入 $C k$ 个例外即可。

因此各组独立以概率 $u_B$ 报告全体自旋，允许组间有交点，有
$$
       E_A D(\nu_{\cup_{B\in A}B}\Vert\mu_{\cup_{B\in A}B})
                  \le C\left(1+\sum_B u_B\right)\rho\,D(\nu\Vert\mu).
$$
用[逐组加入的导数](successive.md#独立报告的熵)，已读组联合至多钉住组数的 $b$ 倍个点，给定这些组后新组内已知的点不再产生相对熵。三维零磁化时，$n$ 组等概率抽取 $U$ 阶个组，系数为 $C(1+U)U n^{-1/3}$。

当每组任意大时，一般的 Fourier 相位可张满所有内部方向。上述证明在这种情形尚不能保证存在共同隐轴。
