# 弱高斯记录的平均恢复量

研究推导，待复核。取三维最近邻铁磁 XY 在 $0<\beta<\beta_c$ 的全格自由态。对给定位置集 $D$，记录
$$
     Y_i=\sqrt t\,s_i+Z_i\quad(i\in D),
$$
其中 $Z_i$ 是独立于自旋的独立二维标准高斯向量。定义
$$
 q_D(x,t)=\mathbb E\big|\mathbb E[s_x\mid Y_D]\big|^2 .
$$
记录按真实自旋的联合律生成，以下不用确定外场上的一致协方差支配。记 $C(x)=\tfrac12\mathbb E(s_0\cdot s_x)$。

## 结论

在假定的开区间 $\beta_\chi<\beta<\beta_c$ 内，对全空间记录有
$$
      \boxed{\qquad
      \sum_{k\ge1} 2^{k/2}q_{\mathbb Z^3}(0,2^{-k})<\infty,\qquad
      q_{\mathbb Z^3}(0,t)=o\big(\sqrt t/\log(1/t)\big).
      \qquad}                                                       \tag{1}
$$
若在更大的某个 $s<\beta_c$ 有 $G_s(x)\lesssim(1+|x|)^{-p}$，$1\le p<3/2$，则 $q_{\mathbb Z^3}(0,t)\lesssim t^{p/2}$。

对单个格平面 $\Pi=\mathbb Z^2\times\{0\}$，只需 $0<\beta<\beta_c$。对所有整数 $r$ 一致有
$$
 \boxed{\qquad
    \mathbb E\left|
       \frac{\mathbb E[s_{r e_3}\mid Y_\Pi]}{\sqrt t}
             -\sum_{i\in\Pi} C(i-r e_3) Z_i
              \right|^2 \longrightarrow 0
       \quad(t\downarrow0).
 \qquad}                                                            \tag{2}
$$
特别是 $q_\Pi(r e_3,t)/t=2B_r+o(1)$，$B_r=\sum_{i\in\Pi} C(i-r e_3)^2$，且 $B_r\to0$。这些结论允许先给完整的无限面记录，再减弱强度。右侧线性项使用原始噪声，等式在自旋与噪声的联合空间上解释。未假定把无限和中的 $Z_i$ 换成 $Y_i$ 后仍有二次可积性。

## 有限维的两个熵损失

先以 $X$ 表示任意有界中心化实向量，$\mu$ 为其律，$Y=\sqrt t X+Z$，$Z$ 为独立标准高斯。给定 $Y$，再独立抽取一份同条件律的 $X'$。记
$$
  G=\mathbb E XX^{\mathsf T},\quad
  A=\mathbb E X{X'}^{\mathsf T}
       =\mathbb E\big[\mathbb E[X\mid Y]\mathbb E[X\mid Y]^{\mathsf T}\big],
  \qquad R=Y-\sqrt t(X+X').
$$
记 $D$ 为相对熵，$\gamma$ 为标准高斯律。对任意 $v>0$，
$$
 \boxed{\quad
   (v-t)\operatorname{Tr} A+D(Y\Vert\gamma)+D(R\Vert\gamma)
       \le \log\int e^{v x\cdot x'}d\mu(x)d\mu(x').
 \quad}                                                           \tag{3}
$$
确实，令 $f_x(y)=\exp(\sqrt t\,x\cdot y-t|x|^2/2)$，$p(y)=\int f_x(y)d\mu(x)$。$(X,X',Y)$ 的联合律相对于 $\mu\otimes\mu\otimes\gamma$ 的密度为 $f_x(y)f_{x'}(y)/p(y)$。将末变量平移成 $R$ 后，密度等于 $e^{t x\cdot x'}/p(y)$，故相对熵为 $t\operatorname{Tr}A-D(Y\Vert\gamma)$。按两个边缘 $(X,X')$ 和 $R$ 分开取下界，对前者用测试 $v x\cdot x'$ 的熵变分式即得 (3)。直接展开还得到
$$
          \operatorname{Cov}Y=I+t G,\qquad
          \operatorname{Cov}R=I-tG+2t A .                           \tag{4}
$$

对任一有限自旋窗取 $X=(s_i)$。在 (3) 令 $v=2t$，舍去两个非负熵项，得到
$$
          t\sum_{i\in D}q_D(i,t)
            \le\log\mathbb E_{\mu\otimes\mu}
                        \exp\Big(2t\sum_{i\in D}s_i\cdot s'_i\Big).   \tag{5}
$$
若 $D$ 为增长立方体，除以体积后右边的极限等于[双层每点增压](tilt.md#只保留末两段的双层界)。可先在任意有限窗内沿竖边强度积分，被积函数沿自由扩盒非减，内点用固定小盒夹逼。左边由条件期望的投影单调性同样在内点夹逼。由该页 (6)–(7) 和竖边响应随同向场不减，立即得 (1) 及其幂次版本。

## 记录两张面

令 $r\ge1$，$D_r=\Pi\cup(\Pi+r e_3)$。另约定 $D_0=\Pi$，每个点只计一次。记
$$
   b_0=B_0,\qquad b_r=B_0+B_r\quad(r\ge1).
$$
设 $P_r(v)$ 为 $D_r$ 上双层竖边的每记录点对数增压，每张面取同一正方形，再送边长到无穷。则
$$
                       P_r(v)\le b_r v^2+o(v^2)                     \tag{6}
$$
一致于 $r\ge0$。这是[平面双层估计](plane.md#面上的双层重叠)的上界。确实，行平方和至多为 $b_r$，由反射 Cauchy 有 $0\le C(i-r e_3)\le C(i)$，故 $b_r\le2B_0$ 且 $B_r\to0$ 由支配收敛。两面齐向场的每点增压由 Cauchy 至多为单面 $2h$ 压强的一半。对称使两面中心磁化相同，由压强割线得 $o(h^{1/3})$，一致于间距。原来的全部开路估计于是仍适用。

在 (3) 用两面或单面同尺寸方窗，除以记录点数后送边长到无穷。记 $q_r(t)=q_{D_r}(0,t)$，则迹项平均趋于 $q_r(t)$，同样只需内点夹逼。先用 (5) 及 (6) 得 $q_r(t)=O(t)$，在全部 $r$ 上一致。因而有限窗的 $A$ 的各项也都是 $O(t)$，按条件期望单调性与 Cauchy 即得。

固定 $L\ge1$，在每张面内分割成边长 $L$ 的方块。对 (3) 中每个熵按块取边缘下界。再由同协方差的高斯最大熵，一块上协方差为 $I+W$ 的中心化记录，相对标准高斯的熵至少为
$$
        \tfrac12\operatorname{Tr}[W-\log(I+W)]
                    =\tfrac14\operatorname{Tr}W^2+O_L(\|W\|^3).
$$
对 $Y$ 和 $R$ 用 (4)，同一块的两个熵之和至少为 $t^2\operatorname{Tr}G_L^2/2-O_L(t^3)$，其中 $G_L$ 是单面一块的完整两分量协方差。记 $b^{(L)}=\operatorname{Tr}G_L^2/(2L^2)$，则 $b^{(L)}\to B_0$。于是对每个 $\delta>0$，在 (3) 用 $v=(1+\delta)t$ 并代入 (6)，得
$$
       \delta\,q_r(t)/t\le (1+\delta)^2 b_r-b^{(L)}+o_{L,\delta}(1).
                                                                    \tag{7}
$$
当 $r$ 固定且非零时也可把两面相对的块合并成一块，此时 $b^{(L)}$ 换成两面合块的同式归一化，极限为 $b_r$。当 $r\to\infty$ 时用 (7) 原式即可。先送 $t\downarrow0$，再送 $L\to\infty$，最后令 $\delta\downarrow0$，有
$$
                    q_r(t)\le 2t b_r+o(t)
$$
一致于 $r$。实际上检验固定 $r$ 和趋于无穷的两类子列已足够。

## 线性项与单面投影

固定 $r$ 时，对 $m_{D_r}=\mathbb E[s_0\mid Y_{D_r}]$ 有
$$
       t^{-1/2}\mathbb E[m_{D_r}\cdot Y_i]=2 C(i)\quad(i\in D_r).
$$
故对任意固定有限子集 $J\subset D_r$，将 $m_{D_r}/\sqrt t$ 与 $\sum_{i\in J} C(i)Y_i$ 作平方差，送 $t\downarrow0$ 得上极限至多为 $2\sum_{D_r\setminus J} C(i)^2$。在有限集上再把 $Y_i$ 换成 $Z_i$ 不改此上界。于是 $m_{D_r}/\sqrt t$ 在二次范数下趋于全 $D_r$ 的噪声线性项。只保留另一张面的记录即作一次条件期望。不保留的噪声与所留记录独立，保留的噪声先在固定有限集上逼近为记录再取极限，即得 (2) 对固定 $r$ 的结论。

若 $r\to\infty$ 且 $t\downarrow0$，上段取 $J\subset\Pi$ 固定，此时 $b_r\to B_0$，送大 $J$ 后仍得到 $m_{D_r}/\sqrt t$ 与本面噪声线性项之差趋零。投影到另一张面后上界趋零。再用两面对称及 $B_r\to0$，得到 (2) 所要求的一致性。负间距直接反射即可。
