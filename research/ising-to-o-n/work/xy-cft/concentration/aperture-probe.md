# 窄缝和移动磁窗的局部误差

**研究推导，待复核。** 沿用[公开相位的试验](aperture.md)。写 $\Gamma$ 为共同相位及全部块参数，$f$ 为固定光滑紧支实窗，置
$$
    f_N^\Gamma(x)=\sum_i f(ri)b_i\phi_i(x/r),\qquad
    m_N=E[b_i m_i],\qquad A_f=f_N^\Gamma-m_N f .
$$
这里 $m_i=\int \phi_i$。$m_N$ 与格号无关，且有一致严格正下界。由[保留点的间距](aperture.md#格点间距与支链)，所有实际窗合计的覆盖重数有界，$A_f$ 上确界一致有界。记 $D=N^\beta$，它是最大位移的格数上盖，允许乘固定常数。

## 局部二范数

设 $r\le l\le1$，$\chi_l$ 支在任一固定中心、半径 $C l$ 的球内，$|\chi_l|+l|\nabla\chi_l|\le C$。则
$$
 \boxed{\qquad
      \|\Phi(\chi_l A_f)\|_{L^2(\Phi,\Gamma)}
        \le C_f l^{3-\Delta}\min\{1,(D/(Nl))^\gamma\},
           \qquad\gamma=(3-q)/2 .
 \qquad}                                                            \tag{1}
$$
允许 $l=1$ 时截断在所用的固定盒上恒为一。令 $n=Nl$。当 $n\le D$ 时直接用有界支撑和振幅，以下设 $n>D$。

**搬回原位。** 将 $b_i\phi_i$ 换成 $b_im_i\psi(\cdot-i)$。以格单位宽度 $\lceil D\rceil$ 的确定小块分组。每组的这一差积分为零，支在本组固定倍范围内，上确界有界；只有 $C(n/D)^3$ 组与所用截断有关。把截断乘子先换成组心值，误差付 $C D/n$。按[零积分块的两次消去](chart-probe.md#带小尺度截断的二阶界)，得 (1) 右侧。最后把均值 $\sum_i m_N f(ri)\psi(x/r-i)$ 换成 $m_N f$，有界一阶导数和单位分拆给 $O(r)$ 的一致误差。

**给定相位的随机系数。** 改动边长 $L$ 及更大的层，每个 $m_i$ 的变化至多 $C L^{-1+\beta}$。给定相位后，用两点的共同祖先和其余参数的独立性得
$$
       |\operatorname{Cov}(b_i m_i,b_j m_j\mid S)|
                       \le C(1+|i-j|)^{-2+2\beta}.
$$
相应磁核再付 $C r^{6-q}(1+|i-j|)^{-q}$。按距离求和，二范数至多
$$
            C l^{3-\Delta} n^{-\min(\gamma,1-\beta)}
                                      \sqrt{1+\log n}.
$$
因 $0<\gamma<1$ 和 $\beta>0$，此界已被 (1) 覆盖，注意 $D\ge n^\beta$。

## 共同相位的周期项

剩下 $E[b_i m_i\mid S]-m_N$。按 $S\bmod L$ 的信息从小到大，记相邻二幂条件均值之差为 $a_{i,L}$。每个 $L=2,\ldots,2N$ 的这一档随 $i$ 为 $L$ 周期，且每个完整周期平均为零。其逐点上界为
$$
 |a_{i,L}|\le C L^{\beta-1}
       +C\sum_{\substack{P\ge L\\P^\beta<L}}
             \frac LP\,
      \mathbf1_{\{\text{某一坐标距 }S+(L/2)\mathbb Z^3
                             \text{ 的对应格面至多 } C P^\beta\}}.   \tag{2}
$$
总和中的 $P\le2N$ 遍历二幂。确实，两种补齐高位的选择在小于 $L$ 的层一致。只看窗积分的变化已经由首项支付。对边长 $P$ 的删除，给定 $S\bmod(L/2)$ 或 $S\bmod L$ 后，若 $P^\beta<L$，一个坐标必须贴近所写格面，且补齐高位后至多 $C L/P$ 的概率中选；若 $P^\beta\ge L$，概率至多 $C P^{\beta-1}$，按 $P$ 求和归入首项。

**$L\le n$。** 以完整 $L$ 周期分组。按 (2)，一组内绝对系数和至多 $C L^3 L^{\beta-1}$。同样的平均因子可用于绝对二点核的行和。具体地，在物理宽度 $d=L/N$ 的周期盒及固定倍邻域内，厚度为 $O(P^\beta/N)$ 的一条薄片与 $|x-y|^{-q}$ 的卷积上确界至多
$$
                         C d^{3-q} P^\beta/L .
$$
这是 $q<2$ 的切向积分，扩大一个原格宽度容纳平滑窗也成立。乘上 $L/P$ 并求和后至多 $C d^{3-q}L^{\beta-1}$。因此每组的自配和与相邻组的配对至多 $C d^{6-q}L^{2\beta-2}$。较远的配对按两块积分为零消去，费用同样多出 $L^{2\beta-2}$。为用零积分，把 $f(ri)$ 和 $\chi_l$ 在周期盒内都换成常值，误差有额外 $C L/n$ 因子；不作零积分时按行和及绝对质量逐壳求和，误差至多 $C l^{3-\Delta} L^{\beta-1} L/n$。最终本档至多
$$
                  C l^{3-\Delta} L^{\beta-1}(L/n)^\gamma .
$$
二幂求和由 (1) 覆盖，因为 $\min(\gamma,1-\beta)>(1-\beta)\gamma$。

**$L>n$。** 首项求和只付 $C n^{\beta-1}$。任一薄片项碰到截断球的概率至多 $C n/L$，由均匀相位及 $P^\beta\le 2D\le2n$。碰到时，同一切向积分及绝对质量估计给二范数至多
$C l^{3-\Delta}(L/P)(P^\beta/n)$。
对相位平方平均后多得 $\sqrt{n/L}$，所以除 $C l^{3-\Delta}$ 外，合计至多
$$
                n^{-1/2}\sum_{n<L\le2N} L^{\beta-1/2}
                        \le C (D/n)^\gamma .
$$
当 $\beta<1/2$ 只需首个二幂的固定倍；$\beta>1/2$ 用最后一个二幂，利用 $\gamma>1/2$ 及 $n\le N$。等号处的对数同样被吸收。证明 (1)。

## 分离探针与移心

以[互离的磁探针](chart-probe.md#一阶响应只读互离的探针)定义 $F_N$、$F^\Gamma$ 和 $F$。$F_N$ 仍只读实际数据，系数不随删点改变。每格最多在一个磁窗内出现，未保留格的纯噪声均值为零。由 (1) 对全窗的弱收敛及分离响应核光滑，原先的结论仍为
$$
             E[S_{D_0} F_N]=m_N^m W(f_1,\ldots,f_m)+o(1).           \tag{3}
$$
因最大物理位移 $O(D/N)$ 趋零，互离支撑的固定间隙得以保留。

给定 $\Gamma$，令 $U_J^\Gamma=E_\xi[R_J\mid\Phi,\Gamma]$。其磁支持支在半径 $C K/N$ 内，中心相对几何中心移动至多 $C D/N$。设 $u=K/N$。由 (1) 得
$$
 \left|E_\Gamma\operatorname{Cov}_\Phi
               (U_J^\Gamma,F^\Gamma-m_N^m F)\right|
             \le C B_K N^{-\sigma}u^q,\qquad
       2-q<\sigma<(1-\beta)\min\{\gamma,3-\Delta-q\}.               \tag{4}
$$
证明仍按[普通混合中的逐层删窗](chart-probe.md#只用普通混合处理随机误差)。对半径 $l\ge C D/N$ 的圈取几何中心，用 (1) 及任意固定高矩插值。因
$\min(1,(D/(Nl))^\gamma)\le N^{-\sigma}l^{-\sigma/(1-\beta)}$，
可取略高于二的范数，仍保留 $C N^{-\sigma}l^{3-\Delta-\sigma/(1-\beta)}$。到半径 $C D/N$ 以内，若还需继续删窗，就改在给定 $\Gamma$ 后的实际中心处删，改心的过渡圈也包含在固定倍范围内。对这些圈只用有界窗，费用 $C l^{3-\Delta}$，求和另付
$$
            C B_K u^q (D/N)^{3-\Delta-q}.
$$
若 $u\ge D/N$ 则无此项。因 $(1-\beta)(3-\Delta-q)>\sigma$，费用已被 (4) 覆盖。内层无需对随机中心另作 (1) 的一致估计。
