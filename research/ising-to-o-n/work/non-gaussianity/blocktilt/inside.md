# 在宽纪录内取小窗可去掉向外正则性

**研究推导，待复核。** 三维最近邻零场球面，固定整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度周期热力学极限，设 W。沿用[轴盒](carrier.md#结论)的 $G,g_r,\mathcal H_r,m_p(r)$，记 $d_r=b_r/g_r$。$r,s$ 均为 $3/2<\rho<2$ 的宽二荷纪录，$r/s\to0$。本页不对内尺度的磁核在无穷远的衰减另加条件。

## 结论

有
$$
 \boxed{\qquad
     d_s\le(1+o(1))d_r,\qquad
     m_p(s)\gtrsim_p m_p(r)\quad\text{若}\quad d_s/d_r\longrightarrow1 .
       \qquad}                                                      \tag{1}
$$
$p$ 是任意固定正整数。具体取外尺度非负窗 $H$，支于 $c s\le |a|\le C s$，$G(0,H)=1$。假设按概率 $G(0,a)H_a$ 独立抽取两点 $a,b$ 时，
$$
           \lim_{\epsilon\downarrow0}\limsup\Pr(|a-b|<\epsilon s)=0 .
$$
对任一非负光滑紧支内尺度概率窗 $f$ 及其格胞权，有
$$
      \boxed{\quad
       1+o(1)\ \ge\ \frac12\pi[z_H^2\bar z_f^2]\
                           \ge\ d_s/d_r-o(1).
             \quad}                                                 \tag{2}
$$
右端仅为绝对误差。在 $d_s/d_r\to1$ 时，$W=g_r H$ 在每个固定内盒上都满足[两腿取等 (1)](distant.md#二腿取等时任意远窗的全部磁-wick-系数)，从而[全部磁 Wick 逼近 (2)](distant.md#结论)和[微观端点传递 (1)](span.md#结论)都成立。

## 内侧再取一份纪录

任一给定子列上都可以进一步取 $l\to\infty,\ l/r\to0$，使 $l$ 为某 $3/2<\rho_1<2$ 的宽纪录，且 $d_l/d_r\to1$，$l$ 的磁核满足[向外正则性 (1)](horizon.md#结论)。
说明选取法。取 $\rho<\rho_1<2$，写 $r_j=2^{-j}r$，暂设 $r$ 二进。令 $0\le j\le\log_2 r$，
$$
     t_j=\log_2(b_{r_j}/b_r)-\rho_1 j,\qquad
                       H_j=\max_{k\ge j}t_k .
$$
将 $t_j=H_j$ 的位置标一，其余标零。任一标一的位置都是 $\rho_1$ 的宽纪录，向下取整至二进尺度只多付 $2^{\rho_1}$。由于轴值不增，$0\le H_j-H_{j+1}\le\rho_1$，严格下降限于标一处。又
$$
            H_0\ge0,\qquad H_j\le C-(\rho_1-\rho)j .
$$
故对前 $J$ 格，标一位置至少有 $((\rho_1-\rho)J-C)/\rho_1$ 个。

由[紧倍率段 (2)](../frame/rigid.md#分离词)可取 $J\to\infty$ 足够慢，使 $r_J\to\infty$ 且在 $0\le j\le J$ 一致有 $d_{r_j}/d_r\to1$。仿[纪录上升量的平稳极限](../onset/recurrent.md#只对纪录上升量取平稳极限)，对标记列在前 $J$ 处的平移作经验平均，越界补零。极限是双边平移不变概率，原点标一的概率有正底。由回归定理，取支撑内一列使原点和无穷多个负位移 $-k_i$ 均标一，$k_i\to\infty$。可由实际中心 $j\to\infty,\ J-j\to\infty$ 逼近此列。以 $l=r_j$ 取磁链极限，每个固定 $i$ 的 $2^{k_i}l$ 最终也为 $\rho_1$ 的宽纪录。因此对其磁核 $\mathcal G$ 有
$$
                 \mathcal G(v)\le C'(u/v)^{\rho_1}\mathcal G(u)
                 \qquad(0<v\le u,\ u=2^{k_i}).
$$
对二荷轴值用纪录，按[分离极限](../frame/rigid.md#分离词)换成普通核即可。$C'$ 与 $i$ 无关，可将右边指数稍增，即得所需正则性。一般 $r$ 先向下取整至二进尺度；该尺度的纪录常数只多付固定倍数，$d$ 的相对差由紧倍率段控制。

## 把小窗移遍内盒

考察实矩阵及行
$$
        L_{ij}=\tfrac12\pi[z_H^2\bar z_i\bar z_j],\qquad
        e_i=G(H,i),\qquad D=ee^\top-L .
$$
在内盒上 $e_i\to1$ 一致，由普通外腿的空带格差。由[一访矩阵 (1)](../traceaxis/active.md#一访的矩阵)有 $D\succeq0$。还有 $0\le D_{ij}\le e_i e_j$。上界用 $L\ge0$ 逐元，下界是在固定正源 $z_H$ 后，对两枚负标记用 Rayleigh。确实 $\pi\exp(z_H+\sum u_i\bar z_i)$ 在 $u$ 上有实稳定逼近，见所引一访矩阵的第二种证明。对 $u_i,u_j$ 在实零点取对数混合二阶导非正，重复指标也成立，所得即 $-D_{ij}\le0$。

先沿进一步子列令 $\theta=\lim d_s/d_r$。上界有限，由[两团四点 (1)](../onset/pin.md#结论)在两团宽度 $s,r$ 上的下界和普通四点上界直接得到。若 $\theta=0$ 则 (2) 已成立。设 $\theta>0$，选上节的 $l$。令 $\varphi_u$ 为固定光滑概率窗按 $l$ 缩放，再平移到格点 $u$ 的格胞权。则在 $|u|\le Cr$ 一致有
$$
                         L(\varphi_u,\varphi_u)\to\theta .
$$
事实上将 $u$ 平移成原点，普通外行的归一化只差 $1+o(1)$。在抽取的两外点距离至少 $\epsilon s$ 时，对任何这样的点列及中心列都可使用[全分量双弱系数 (11)](residue.md#分离的两枚外点)，因 $d_s/d_l\to\theta>0$。去掉更近的外点对时，按点用普通四点上界，归一后只付其抽样概率的固定倍数。故有上述一致极限，特别 $\theta\le1$。

令 $\widetilde f=\sum_u f_u\varphi_u$。因 $l/r\to0$，有 $\|\widetilde f-f\|_1\to0$。按 $D$ 的半正定性，
$$
       D(f,f)=D(\widetilde f,\widetilde f)+o(1)
            \le\sum_u f_u D(\varphi_u,\varphi_u)+o(1)
            \ \longrightarrow\ 1-\theta
$$
其中末尾极限指右端。于是得 (2)。这一论证没有把 $l$ 的固定倍数盒直接扩大到 $r$。

当 $\theta=1$，对任一固定内盒，取一份 $f$ 使该盒及其小邻域上的密度有正底。由 $D_{ij}$ 逐元非负且有界，$D(f,f)\to0$ 便使盒内 $r^{-6}\sum_{i,j}D_{ij}^2\to0$。这正给所需两腿取等。对任意 $H\in\mathcal H_s$，两外点靠近的概率至多为 $O((\epsilon+1/s)^3)$。以极小窗作 $H$，应用[微观端点传递 (1)](span.md#结论)即证 (1)。
