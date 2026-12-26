# 已读真过去和高斯报告后扣除两根的裸主项

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，假设非零全格距磁极限 W。沿用[贴边观测](coast.md)的记号。下面给出[真外部的双根主项](../witten/posterior.md)在整张真过去和有界倍数的自然半径上的版本。本页不设柱曲率、全正单臂或单盒恢复，允许相同位置、不同分量及贴着真面的报告。

## 结论

给出过格点的坐标面及其后方全部真角 $V$，另读
$$
         Y=A(s_i/\sqrt{\chi_R})_{i\in D}+W_0 ,
                    \qquad \|A\|\le A_0,
$$
$W_0$ 为独立标准高斯。目标 $i,j$ 均在前侧且距面至少 $c_0 R$，目标和报告总直径至多 $C_0 R$，报告点到面无需任何余量。写
$$
         G(x)=E[s_0\cdot s_x],\qquad
         F_{ij}=s_i s_j^{\mathsf T}-\tfrac12 G(i-j) I_2,\qquad
                     h=1\vee|i-j|_\infty\le R .
$$
对任意 $1\le p<\infty$ 和 $0\le\eta<3/2-2\Delta$，可选只依赖 $\eta$ 及模型的 $\delta>0$，使
$$
  \boxed{\begin{aligned}
      \|E[F_{ij}\mid V,Y]\|_p
                      &\le C g_R^2(h/R)^\delta,\\
      \|E[F_{i+v,j+v}-F_{ij}\mid V,Y]\|_p
                      &\le C g_R^2(h/R)^\delta(|v|/R)^\eta
                                      \qquad(0<|v|\le cR).
     \end{aligned}}                                                 \tag{1}
$$
这里 $c$ 充分小，矩阵可用任一固定范数。常数与原格尺度及报告维数无关。匹配资料可任意后处理，或在[平移参考](coast.md#结论)下改用有某个 $1+\epsilon$ 阶密度矩一致上界的输入。只需给定后侧，未将真角记录延至整个包围外部。

例如记 $M=E[\,\cdot\mid V,Y]$，即有
$$
         \operatorname{Cov}(s_i,s_j\mid V,Y)
            =\tfrac12 G(i-j)I_2-(M s_i)(M s_j)^{\mathsf T}
                                  +O_{L^p}\big(g_R^2(h/R)^\delta\big).
$$
单点相撞时，后验二阶矩到无场二阶矩的偏差比后验均值的自然平方尺度小一个严格幂。

## 局部高斯展开

只须给出前侧每个报告点振幅 $A_0$ 的双分量独立报告，使用[贴边观测的条件均值平移](coast.md#结论)，并在新参考 $\mu\otimes\gamma$ 下证明未归一分子 $N_F$ 的任意固定 $p\ge2$ 阶估计。最后用正负密度矩、压缩和 Hölder 即有 (1)。以下 $F$ 取 $F_{ij}$ 的任一实矩阵元。

选
$$
       \Delta<\nu<3/4,\qquad 0<\alpha<1,\qquad
                  \sigma=3\alpha/2-2\nu>\eta,\qquad
       0<\epsilon<1,\quad (1-\epsilon)(3/2-\nu)>\nu .
$$
写 $q_w=(\chi_w/\chi_R)^{1/2}\lesssim(w/R)^{3/2-\nu}$，$w\le R$。在距面至少 $c_0R/2$ 的两只半径 $w$ 格盒内取报告子集 $B$，两盒可重合或相距遥远。$\mathcal P_j(B)$ 对 $B$ 的高斯变量取第 $j$ 阶混沌，$\mathcal P_{\ge j}$ 取相应高阶尾。对任意原场读数 $H$，
$$
              \|\mathcal P_{\ge j}(B) N_H\|_p
                            \le C_p q_w^j \|H\|_{2p},\qquad j=1,2 .
                                                                    \tag{2}
$$
事实上先将 $B$ 上的振幅放大 $\sqrt{p-1}/q_w$ 倍。两盒上只付本尺度的固定剂量，重叠处任意分给一盒，[双样本密度](echo.md#不同尺度的密度)与[贴边的集中](coast.md#薄带的中心化费用)仍给放大分子的 $p$ 阶范数界。以 $q_w$ 衰减 $B$ 上的高斯坐标，在这些坐标的二阶范数中，第 $j$ 阶以上至多付 $q_w^j$。再以 $1/\sqrt{p-1}$ 衰减，由高斯超收缩回到目标 $p$ 阶。余下坐标一直用 $p$ 阶范数。也可在 (2) 中删去其它任何一部分报告。$\mathcal P_0$ 是收缩，$\mathcal P_1$ 的 $p$ 阶范数至多 $\sqrt{p-1}$，同理由一阶高斯矩得出。

## 共同平移的一层

取[平滑层差](batch.md#每个目标的一组尺度)，此处只移动 $i,j$ 的共同位置。令 $P_t=1-(1-\psi_t)^{*M}$，$\psi_t$ 为该文的离散光滑概率窗，$\psi_1=\delta_0$。从 $P_1 F=F$ 开始，以二进 $t$ 取
$$
                 A_t=(P_t-P_{2t})F ,
$$
直至 $t$ 达到 $c_1R$ 量级，留下最后一个低频 $P_{t_*}F$。固定的 $c_1$ 充分小，使全部平移留有位置余量。核 $P_t-P_{2t}$ 支在半径 $C_M t$，系数模至多 $C_M t^{-3}$。令 $F_t$ 统一表示该层或末层。由[两根先验界](ternary.md#两次平移及上界)，有某个 $\delta_p'>0$ 使
$$
                 \|N_{F_t}\|_p\le C_p g_t^2
                                    \min(1,(h/t)^{\delta_p'}).
                                                                    \tag{3}
$$
要另证，记 $L_t=1+\log(R/\min(h,t))$，
$$
                 \|N_{F_t}\|_p\le C_p L_t^B g_t^2 (t/R)^{3\alpha/2}.
                                                                    \tag{4}
$$
只需 $t/R$ 充分小的层，其余层由 (3)。设
$$
               r=\left\lfloor c_2 R (t/R)^\alpha\right\rfloor
$$
其中 $c_2>0$ 充分小，取 $t/R$ 的阈值使 $r\ge100 C_M t$。写 $D_w$ 为表中距 $i$ 或 $j$ 小于 $w$ 的部分，$N^w$ 为去掉 $D_w$ 后的分子，即在 $D_w$ 取 $\mathcal P_0$。

* $D_r$ 没有活跃坐标时，算 $N^r_{F_t}$。用 $P_t-P_{2t}$ 的一枚 $\psi_t-\psi_{2t}$ 及 $M-1$ 个平均位移差的分解，保留任意预定多的同轴差。由[三点移动 (1)](cluster.md#共同位移)的两根版，取 $d=r/2,\ b\asymp t$，相对于 $g_t^2$ 可得 $C L_t^B (t/r)^J$。因 $t/r\lesssim(t/R)^{1-\alpha}$，预选 $J$ 足够大即达 (4)。
* $D_r$ 至少二阶，或 $D_r$ 恰一阶且 $D_{2r}\setminus D_r$ 非零阶时，均可先取 $D_{2r}$ 的二阶以上投影，随后作各所需投影。由 (2) 及先验界，上界为 $C_p g_t^2 q_{2r}^2$。因 $3-2\nu>3/2$，已给 (4)。

只余 $D_r$ 恰一阶而 $D_{2r}\setminus D_r$ 取零阶的情形。精确表达式为
$$
          \frac{A_0}{\sqrt{\chi_R}}
              \sum_{z\in D_r}\sum_{c=1,2} y_z^c\,
                                                N^{2r}_{F_t s_z^c}.
                                                                    \tag{5}
$$
这里 $D_{2r}$ 与真面分开，因而没有减条件均值，一阶 Hermite 腿就是相应位置的原磁分量。该式保留这一腿，是以下多取一个尺度因子的关键。

## 保留这一根直到下一枚报告

令 $w$ 取 $2r,4r,\ldots$，至最后的 $w_*\asymp R$，$w_*$ 不超过 $c_0R/100$ 与 $R/100$ 中较小者。对 $H=F_t s_z^c$，
$$
          N_H^{2r}=N_H^{w_*}+
                \sum_{w<w_*}\mathcal P_{\ge1}(D_{2w}\setminus D_w) N_H^w .
                                                                    \tag{6}
$$
这是以首次出现的第二枚报告分组的望远镜，不对给定外场下的逐点磁响应取模。写 $\mathcal Q_w$ 为和式中的投影，末层 $\mathcal Q_{w_*}=1$。断言每项满足
$$
                \|\mathcal Q_w N_H^w\|_p
                        \le C_p L_t^{B'} g_t^2 g_w q_w^{1-\epsilon}.
                                                                    \tag{7}
$$

从格长一至 $u_*\asymp w$，在 $H$ 上再作一次共同平移的平滑层分解，移动两根及 $z$，取足够多的有限差。末层支持半径取得小于 $w/16$，其它层一样。起初 $z$ 距 $i$ 或 $j$ 不超过 $r\le w/2$，每个位置在剩余表 $D\setminus D_w$ 之前仍有至少 $c w$ 的留白。记取出的层为 $H_u$。由[两次平移的三根先验矩](ternary.md#两次平移及上界)，
$$
              \|H_u\|_{2p}\le C_p g_t^2 g_u,\qquad
              \|\mathcal Q_w N_{H_u}^w\|_p\le C_p q_w g_t^2 g_u .
$$
第二式用了 (2)。在末层 $w=w_*$ 没有投影，$q_{w_*}\asymp1$ 仍成立。另一方面，[三枚点同时移动](cluster.md#共同位移)的第二种读数在非末层给
$$
         \|\mathcal Q_w N_{H_u}^w\|_p
                     \le C_{p,J} L_t^{B_J} (u/w)^J g_t^2 g_u .
$$
因 $d\asymp w\gtrsim t$，所付对数不依赖 $u$。在平滑分解中，未保留的其它位移差可展开取绝对值，所有项都在同一余量内。两界按 $1-\epsilon,\epsilon$ 作几何平均，取 $J\epsilon>\nu$，由 $g_u/g_w\lesssim(w/u)^\nu$ 对 $u$ 求和即得 (7)。参数先选 $J$ 和平滑次数，再把 $t/R$ 的阈值取到使 $2r$ 足够大，保证两次分层的末端都有余量。

在 $D_r$ 的独立高斯上，(5) 每个 $w$ 的项只有一次齐次，先对这些坐标积分，再按 $p/2$ 阶三角不等式用 (7)，得上界
$$
 \begin{aligned}
     C_p L_t^{B'} g_t^2 \sqrt{r^3/\chi_R}\,g_w q_w^{1-\epsilon}
       &\le C'_p L_t^{B'} g_t^2 (r/R)^{3/2}
                 (w/R)^{(1-\epsilon)(3/2-\nu)-\nu}.
 \end{aligned}
$$
$w$ 的指数严格为正，按二进和即给 (4)。若在 (5) 直接按一阶投影付 $q_r$ 而不保留 $s_z^c$，就只有 $3/2-\nu$，不足以支付两根的 $2\nu$。

## 回到两点

以上 (3)、(4) 允许对 $F_t$ 再取一次共同平移差，右端各多乘 $C\min(1,|v|/t)$。当 $|v|\le t$，用第一枚平滑窗的系数差，除以 $|v|/t$ 后仍满足相同支撑及系数上界，共同位移的消矩阶数保持。大位移时分别在两组中心估计即可。自然盒、$D_r$ 和辅助条带可对两组各自选择，所用分子则同在一份参考上。

将 (3) 和 (4) 换成 $g_R^2$ 单位，分别付 $(t/R)^{-2\nu}$ 和 $L_t^B(t/R)^\sigma$。取充分小的 $\lambda>0$，按 $\lambda,1-\lambda$ 作几何平均，并将 (3) 的最后因子用 $(h/t)^{\lambda\delta_p'}$ 上盖。可令
$$
             (1-\lambda)\sigma-2\nu\lambda
                                    -\lambda\delta_p'-\eta>0.
$$
因此取损失 $(|v|/t)^\eta$ 后，仍有严格正幂可求和。由
$L_t\le 1+\log(R/h)+\log(R/t)$ 以及预留的正幂可吸收全部对数，取 $0<\delta<\lambda\delta_p'$ 便得到所需的两式。再按开头的换测度和压缩给 (1)。

最后将 (3) 的先验矩改用[每阶共同的短距因子](split.md#磁对的平移平均在每阶矩中保留同一个短距因子)。由正则变化，可在全部 $p$ 上同时选 $\delta_p'=\xi$，其中 $0<\xi<D_2-2\Delta$。其余指数不依赖 $p$。例如取 $\alpha$ 充分接近一、$\nu$ 充分接近 $\Delta$、$\xi$ 充分接近 $D_2-2\Delta$，便允许
$$
           0<\delta<
             \frac{(D_2-2\Delta)(3/2-2\Delta-\eta)}
                               {3/2+D_2-2\Delta}.
$$
这里 $D_2$ 是真二荷维数。常数仍可依赖所用的每个固定矩阶。
