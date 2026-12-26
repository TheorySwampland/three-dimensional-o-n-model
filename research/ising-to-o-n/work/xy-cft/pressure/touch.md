# 任意端距比的小盒命中幂次与中间标记下尾

**研究推导，待复核。** 取三维最近邻零场 $\beta_\chi$ 的自由 XY。假设[非零全格距磁场极限](../normalization.md)，沿用[分数阶](mass.md)的 $G,g_r,b_r,d_r=b_r/g_r$ 与复单位普通桥 $\mu_{vp}$。用最大范数。设
$$
       |v|=l,\qquad |p|=R\ge l,\qquad 1\le h\le l/2 .
$$
对任意 $0<\alpha<D_2-2\Delta$、$2\Delta<q<2$，令
$\gamma=2\alpha/(q-1+2\alpha)$。有
$$
 \boxed{\qquad
       \mu_{vp}\{\gamma_{\rm path}\cap Q_h\ne\varnothing\}
                 \le C g_R (h/l)^\gamma .
 \qquad}                                                          \tag{1}
$$
$C$ 不依赖端距比。因 $G(v,p)\gtrsim g_R$，相对命中概率也有同一幂次，后者还可平凡地延至 $l/2<h<l$。对任意只削弱与 $Q_h$ 相接的边的改图，二点的损失有相同上界，因为保留原图避开盒的每一条步列，其权不减。这里将[一般尺度的对数估计](../drift/relay.md)在二荷有相对幂降时改成幂次。

## 保留系数一的二点接力

写 $M(v,p)$ 为**实际避开** $Q_h$ 的普通桥质量，
$F(v,p)=1-M(v,p)/G(v,p)$。由[任意两侧距离的乘积 (3)](../drift/relay.md#不同距离两端的乘积)，对 $l\ge 32(h+1)$，
$$
   0\le G(v,p)-M(v,p)\lesssim h\sqrt{\frac{g_lg_R}{lR}}
           \lesssim g_R\,\frac hl(R/l)^{(q-1)/2}.                   \tag{2}
$$
最后一步用普通二点正则变化。取
$$
       D=(l/h)^{2/(q-1+2\alpha)},\qquad A=\lceil Dl\rceil.
$$
可设 $l/h$ 充分大。若 $R\le 2A$，(2) 即给 (1)。否则 $G(v,p)\asymp g_R$，取 $w=2le_1$、$u=Ae_1$。将证明
$$
       F(v,p)\le F(w,p)+F(v,u)+C D^{-\alpha}.                      \tag{3}
$$

先在有限自由盒用[实际避开的随机图表示](../winding/hard.md)，同时对所有二点有
$M(i,j)=\mathbb E B(i,j)$，其中 $B$ 是同一份随机削弱图的二点并包括外腿振幅。由[差方向换位 (3)](../../large-charge/dipole.md#输入和交换)与 Ginibre，
$$
       |B(v,p)B(w,u)-B(w,p)B(v,u)|
                   \le C_{\rm full}(v+w-p-u)
                   \lesssim g_Rg_A D^{-\alpha}.
$$
末步是[一端裂腿 (3)](../pole/history.md#结论)，同号端 $v,w$ 距离至多 $3l$，远方两枚负腿到原点的较短距离为 $A$。原图 $G$ 自身亦有同一行列式界，且两积均与 $g_R g_A$ 可比。有限盒时下界只在固定全部位置后对充分大的盒使用。

在此盒内记 $b(i,j)=B(i,j)/G(i,j)\in[0,1]$。由两份行列式界，
$$
    b(v,p)\ \ge\ b(v,p)b(w,u)
            \ \ge\ b(w,p)b(v,u)-C D^{-\alpha}
            \ \ge\ b(w,p)+b(v,u)-1-C D^{-\alpha}.
$$
取平均后按[普通桥紧性](../drift/image.md#不损失的方向)送自由穷竭，得到 (3)，没有给下一步的 $F(w,p)$ 引入乘法损失。此处不要求两份随机二点独立。

用 (2) 给 $F(v,u)\lesssim (h/l)^\gamma$，且 $D^{-\alpha}=(h/l)^\gamma$。在 (3) 的第一项将较短半径 $l$ 换成 $2l$ 重复直至到达 (2) 可结算的范围。各项误差按几何级数求和即得 (1)。若初始 $l/h$ 不够大，在 $|v-p|\ge l/8$ 时直接用 $G(v,p)$ 上界即可。否则任一命中路必须离开 $Q_{\lfloor l/3\rfloor}(v)$。以固定数目个半径 $\lfloor l/1000\rfloor$ 的小盒覆盖此盒边界，两个端点离每个小盒的距离均与 $l$ 可比，可用 (2)。$l$ 有界时用 $G\le1$。

## 恢复中间标记下尾的任意距离比

在[指定中间点](fixed.md)中，不再要求两端距 $x$ 的距离可比。写
$$
    A=|a-x|,\qquad B=|b-x|,\qquad
      L=\min(A,B),\qquad V=g_A g_B d_L .
$$
则对该文的体窗或面窗 $P_s(x)$，$1\le s\le L/100$，
$$
 \boxed{\quad
   \int I_x\,\mathbf1_{\{D_s\le t s^k b_s\}}\,d\mu_{ab}
                                 \le C V t^c\qquad(0<t\le1).
 \quad}                                                           \tag{4}
$$
左侧亦可将 $I_x$ 换成 $T_x$ 或将 $D_s$ 换成不同点数 $N_s$。若 $H_{ab}(x)\gtrsim V$，则这是命中 $x$ 后的相对下尾。

说明[移动远端 (2)–(4)](fixed.md#在削弱图中换远端)的改动。令 $1\le r\ll L$、$|a-a'|\le r$，辅助点 $w=x+\ell e_1$，$\ell=\lfloor\sqrt{rL}\rfloor$。以 $q'$ 表示实际时间删路后平方半径表，剂量任意支于 $Q_r(x)$。在该文 (2) 右侧用
$$
 \begin{aligned}
     C^{q'}(2x+w-a-a'-b)
        &\lesssim g_A^2g_B d_L^2/d_\ell,\\
     H^{q'}_{aa'}(x)G^{q'}(w,b)
        &\lesssim g_A^2g_B d_A^2/d_r .
 \end{aligned}
$$
第一式按[共同负源](mass.md#在原测度保留一条配对)，取
$Z_\omega=(z_a+z_{a'})/g_A+z_b/g_B$。对负源的每两枚腿，到 $x$ 的较短距离至少有 $L-r$，故 $c(x,x)\lesssim d_L$、$c(x,w)\lesssim d_L/d_\ell$，而 $c(x)\gtrsim1$，原证明可用。第二式按两端裂腿。两式除以 $V g_A$ 后分别至多为 $C(\ell/L)^\alpha$ 及 $C(r/L)^\alpha$。

左侧平均时，由 (1)
$$
      G(a',w)-\mathbb E G^{q'}(a',w)
              \ \lesssim\ g_A (r/\ell)^\gamma
$$
按穷竭上极限读，因该损失至多是 $a',w$ 间实际命中 $Q_r(x)$ 的质量。用 $G(a',w)\gtrsim g_A$ 及 $H^{q'}_{ab}(x)\lesssim V$，便得
$$
     J(a,b;v)\le C J(a',b;v)+C V(r/L)^\delta,\qquad
                  \delta=\tfrac12\min(\alpha,\gamma).
$$
交换两端也有同一结论。最后按[移动后求和](fixed.md#移动后按盒求和)把 $R$ 换成 $L$、$g_R b_R$ 换成 $V$。所需小窗分数阶本身[允许任意端距比](mass.md#窗与端距)，故得 (4)。
