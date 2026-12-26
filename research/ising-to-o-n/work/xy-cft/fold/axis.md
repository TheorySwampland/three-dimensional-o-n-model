# 逐格同强度的一张转轴表

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，设有非零磁场[全格距极限 W](../normalization.md)。读完整立方体，每格固定强度一，不须删去界面或改变精度。在单一固定的方向表上，包括每格各读一枚实数的情形，得到[分区双根检验](../gradient/color.md)的结论。实际双根上界尚未证明。本页的局部项估计只用 W，不用柱曲率或单盒恢复。

## 测量

沿用[两种读取顺序](../gradient/ward.md#两种固定顺序)的 $\Lambda_N,h=1/N,e=e_1$、基础窗 $\psi$、辅助窗及 $\mathcal Z_i$。设 $q=2\Delta$，$1<q<3/2$。在第 $i$ 格只读
$$
   Y_i=n_i\cdot X_i+\xi_i,\qquad
   X_i=h^\Delta\Phi(\psi_{hi,h}),\qquad
   n_i=(\cos(\lambda_N h i_2),\sin(\lambda_N h i_2)).
$$
$\xi_i$ 为独立标准实高斯，$\lambda_N$ 可作以下任一选择。

* 固定任一非零实数，例如 $\lambda_N=1$。
* 在一列上 $\lambda_N\ne0$，$\lambda_N\to0$ 且
  $$
                       \log(1/|\lambda_N|)=o(\log N).
  $$
  例如 $\lambda_N=1/\log(2+N)$。这时全体方向都可以趋向同一根实轴。

只用所选的一张确定表序列。辅助信号 $\mathcal Z_i$ 的每个向量窗也只取 $n_i$ 方向，并不多给报告。沿特殊共形变形时，**每格原来选定的内部方向固定不动**。

有一个固定的 $\delta>0$，如下文所取。令 $m$ 为 $N^\delta$ 附近的二幂，$V_i$ 是两种顺序的增根得分 $U_{i,m}=S_{J_m}-S_{A_m}$ 的算术平均，$A_l,J_l$ 按[同一格表](../gradient/cell.md#用相同强度增大已读区域)取值。对任何固定光滑实测试 $f$ 支在中央八分之一盒内，取
$$
                F_N(f)=\cos\sum_i h^{3-\Delta} f(hi)Y_i .
$$
无须任何附加的混合假设，有某个 $\nu>0$ 使
$$
                \boxed{\quad
                \sum_i |E[V_i F_N(f)]|\lesssim_f N^{-\nu}.
                       \quad}                                      \tag{1}
$$
因此对任一上述表，若真实得分 $S_{\Lambda_N}$ 与局部和之差在一次范数有固定负幂，即得全场共形。亦可只对 $F_N(f)$ 的配对检验该误差。只要[双根条件](../gradient/ward.md#两种固定顺序)对该表成立，取 $\rho>8+2/\delta$ 即够，按[分区版本](../gradient/color.md#只在一种宽度上求和)将近端宽度改为 $M/4$，只须检验 $M>m$。不需要任何固定的第二轴报告或任意其它方向表上的假设。

## 局部读数的方向扰动

固定 $s=C_\psi m/N$ 覆盖一个根的局部窗。设 $H$ 为一张这样的局部表上绝对值至多一的偶读数，$J=\cos\Phi(u)$ 为任意紧支双分量磁余弦，测试有共同 $C^1$ 上盖。将该表中所有信号方向改成根的方向 $n_i$，用同一噪声和同一读数公式，得到 $H_0$。对每个 $\epsilon>0$，若 $\delta$ 足够小，则
$$
       |\operatorname{Cov}(H-H_0,J)|
                    \lesssim_\epsilon m^{6-q} s^{q+1-\epsilon}.     \tag{2}
$$
这对任意变化不超过 $Cs$ 的方向扰动均成立，不要求读数只看一色，沿途可以混合两个分量。具体地令 $L_0$ 为改成统一方向后的信号向量，$L$ 为实际信号，$D=(L-L_0)/s$。取 $P(t)$ 为读数在 $L_0+tD+\xi$ 上与 $J$ 的协方差。由[普通 Hessian 比较](../concentration/hessian.md#分块报告的剂量)，在 $[-1,1]$ 上
$$
         |P(t)|\lesssim m^{6-q}s^q,\qquad
         |P^{(k)}(t)|\lesssim_k m^{3k/2}\quad(k\ge1).
$$
后一式只用高斯平移的 $k$ 阶导数一阶范数及 $\||D|\|_{k}\lesssim_k m^{3/2}$，由各槽的普通磁矩界得到。令 $0<\epsilon<1/2$，取 $k$ 使 $\epsilon k/2>q$。在 $[-s^\epsilon,s^\epsilon]$ 用次数 $k-1$ 的 Taylor 多项式及其导数余项，得
$$
    \sup_{|t|\le s}|P'(t)|
       \lesssim_k s^{-\epsilon}
             (m^{6-q}s^q+s^{\epsilon k} m^{3k/2}).
$$
其中多项式只用固定阶 Markov 不等式。取 $3\delta<\epsilon(1-\delta)$，得 (2)。这个论证中没有将真实数据的后验或得分导数换成常轴输入下的值，只对已截断的同一个函数换了信号。

## 局部项的求和

取 $\epsilon=(q-1)/4$，$\sigma=(q-1)/2$。由移心和独立噪声，$\|V_i\|_p\le C_p h m^{7/2}$ 于任意固定 $p$。它关于整表反号为偶。由于 $n_i$ 只用第二空间坐标，若根离盒面超过 $2m$ 格，过根的第一轴法面反射仍恰交换两次序，因此 $V_i$ 关于相应的数据置换为奇。在 $F_N(f)$ 中将局部共用噪声独立替换，合计代价 $O_f(N^{-1+\Delta}m^5)$，见[共用噪声的计算](../gradient/color.md#只在一种宽度上求和)。积分探针噪声后只剩一枚双分量余弦，其测试是
$$
       \widetilde u_N(x)=\sum_i f(hi)n_i\,\psi((x-hi)/h).
$$
由仿射再生有一致 $C^1$ 上盖。

将 $V_i$ 在高度 $h m^{7/2}s^{-\epsilon}$ 截断，尾用高矩付 $O(hm^{7/2}s^3)$。按此高度归一，内根的同一读数在常轴信号下仍是镜奇，故由[高剂量单色 (5)](offset.md#去掉最后的正源)有 $C_f s^{q+1-\epsilon}$ 界，只要
$$
              C m^{3-\Delta}\le s^{-\rho_0},
$$
$\rho_0>0$ 是该文取 $\epsilon$ 时给出的振幅指数。加上 (2) 即可。至多 $C m N^2$ 个边缘根只用普通 Hessian 比较，给 $C_f m^{6-q}s^q$。也可在内根保留这个 $m^{6-q}$，不必使用该文在任意大剂量处的平凡上盖。截断后若需要中心化，原读数的均值为零，误差已含在尾中。合计
$$
       \sum_i |E[V_iF_N(f)]|
           \lesssim_f N^{-\sigma}m^{7/2+6-q+2+\sigma}
                        +N^{-1+\Delta}m^5 .
$$
因此可取任一
$$
     0<\delta<\min\left\{
           \frac{\epsilon}{3+\epsilon},
           \frac{\rho_0}{3-\Delta+\rho_0},
           \frac{\sigma}{7/2+6-q+2+\sigma},
           \frac{1-\Delta}{5}\right\}.                              \tag{3}
$$
这证明 (1)。

## 从一个空间频率恢复全部颜色

若余项满足上述条件，对每个固定的 $f$ 有 $E[S_{\Lambda_N}F_N(f)]=O_f(N^{-\nu'})$，某个 $\nu'>0$。由[得分恒等式](../gradient/ward.md#反射和接触)，这是
$$
      \left.\frac d{dt} E\cos\Phi_{te}(\widetilde u_N)\right|_0
$$
乘一个趋于一的确定噪声因子。对实参数 $\lambda$ 写
$$
       u_\lambda(x)= f(x)(\cos(\lambda x_2),\sin(\lambda x_2)),
          \qquad
       P_f(\lambda)=\left.\frac d{dt} E\cos\Phi_{te}(u_\lambda)\right|_0 .
$$
由仿射再生和一致二阶导数上界，$\|\widetilde u_N-u_{\lambda_N}\|_{C^1}\lesssim_f N^{-1}$，这里 $\widetilde u_N$ 指采样和。按磁二点，上述导数对实窗在共同支撑和有界 $C^1$ 集上为 Lipschitz，因为只用余弦的一阶导数及一枚速度窗。故 $|P_f(\lambda_N)|\lesssim_f N^{-\min(1,\nu')}$。$P_f$ 是整函数，按每个复紧集的普通磁指数矩及速度窗一阶界即可。因此固定 $\lambda_N=\lambda_*\ne0$ 时得 $P_f(\lambda_*)=0$。若 $\lambda_N\to0$ 且按所述速度趋零，则 $P_f$ 的每个 Taylor 系数都为零，否则首个非零系数会给出比任一固定负幂大的绝对值下界。

对实 $f$ 的有限线性组合极化，在互不相交的各支撑再缩窗。记实分量的 $k$ 点分离核 $S_{a_1\ldots a_k}$，写 $\mathcal K$ 为同时作用于各点的特殊共形微分，方向 $e_1$。所得等式为
$$
        \sum_{a_1,\ldots,a_k}
          (\mathcal K S_{a_1\ldots a_k})(x_1,\ldots,x_k)
               \prod_{j=1}^k n_{\lambda}^{a_j}(x_j)=0 ,
        \qquad n_\lambda(x)=(\cos(\lambda x_2),\sin(\lambda x_2)).
$$
这里导数只作用于磁核，因为在变形的定义中测试不动。固定频率的情形先得 $\lambda=\lambda_*$ 的等式。把全部位置同时缩小 $\tau\in(0,1)$，$\mathcal K S$ 齐次次数为 $1-k\Delta$，因此等式对 $\lambda=\tau\lambda_*$ 成立。两种选法都取得一个频率开段。

改用复基 $Z=X+\mathrm iY,\bar Z=X-\mathrm iY$。将第 $j$ 枚位置的第二坐标记为 $x_{j,2}$，上式就是
$$
          2^{-k}\sum_{\varepsilon\in\{-1,1\}^k}
                e^{-\mathrm i\lambda\sum_j\varepsilon_j x_{j,2}}
                         (\mathcal K S_{\varepsilon})(x)=0 .
$$
在有限个真超平面之外，各个频率两两不同，故每个系数都为零。由分离核的连续性、平移和伸缩得到所有互异位置的所有实分量恒等式，奇阶本来为零。按[从一条 Ward 式到有限群作用](../../ising-ii/mesh.md#第三步从一条-ward-缺损到全部相似变换和反演)得到完整共形协变。
