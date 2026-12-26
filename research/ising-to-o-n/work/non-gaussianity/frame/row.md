# 按一个格点重抽两端，保留真实的一访

**研究推导，待复核。** 有限图零场铁磁单位球面，任意固定有限 $N\ge3$，不设 W。用[端点矩阵 (1)](contact.md#从有限图到两条独立的连线)，此处总窗为任意非负非零表 $h$。写
$$
 z_i=s_i^1+\mathrm i s_i^2,\quad
 H=\langle |z(h)|^4\rangle,\quad
 G_{uv}=\langle z_u\bar z_v\rangle,\quad
 K_{uv}=h_uh_vG_{uv},\quad k=\sum_{u,v}K_{uv}.
$$
$M_i$ 已以 $h$ 作合同，$\sum_i M_i=I_2$。真实普通桥 $\mu_{uv}$ 总质量 $G_{uv}$，记
$$
       J_i(u,v)=h_u h_v\int T_i\,d\mu_{uv}.
$$
本页将 $D$ 用作对称端点概率矩阵，行 $d_i=(D_{iu})_u$，行和 $a_i$，对角元 $s_i^*=D_{ii}=\det M_i$。给定 $M$ 后在 $a_i>0$ 时令 $l_i=d_i/a_i$。$a_i=0$ 时可任取概率表。

## 两个非负核

令 $\gamma=(N-2)/(2N)$，取
$$
           B_i=d_i d_i^{\mathsf T}-\gamma s_i^*D,\qquad
           A_i=\frac1N s_i^*D .
$$
则逐样本有
$$
 \boxed{\qquad
    \frac2N d_i d_i^{\mathsf T}\le B_i\le d_i d_i^{\mathsf T},
        \qquad 0\le A_i\le B_i,\qquad B_i\succeq0 ,
       \qquad}                                                       \tag{1}
$$
前三种比较逐项读取，最后是矩阵序。更有
$$
    \boxed{\qquad
            \mathbb E B_i=\frac{2h_i^2}{NH}K,
            \qquad \mathbb E A_i=\frac{2h_i^2}{NH}J_i .
           \qquad}                                                   \tag{2}
$$
因此任取 $h_i>0$，按 $B_i(u,v)$ 取矩阵样本与有序两端，分母为 $2h_i^2 k/(NH)$。随后以概率 $A_i(u,v)/B_i(u,v)$ 留下这对端点。端点和留取位的联合律恰与以下试验相同。先以 $h_u h_v\,d\mu_{uv}/k$ 取整条真桥，再以这条桥在 $i$ 的绝对占时 $T_i\in[0,1]$ 作留取概率。等式限于一枚标记；不同 $i$ 所需的重权不相同。

证明 (1)。以二阶行列式的极化为内积号，其二次型在 $(a,b)$ 上为 $a^2-|b|^2$。若 $s_i^*>0$，作行列式保持的合同变换使 $M_i=\sqrt{s_i^*}I_2$。在新坐标 $(a'_u,b'_u)$ 上，
$$
 (B_i)_{uv}=s_i^*\big[(1-\gamma)a'_u a'_v
                                      +\gamma b'_u\cdot b'_v\big].
$$
这是 Gram 阵。由 $|b'_u|\le a'_u$ 有 $s_i^*D_{uv}\le2D_{iu}D_{iv}$，用 $\gamma+1/N=1/2$ 即得所需逐项界。$s_i^*=0$ 可直接计算。上述合同可先对角化 $M_i$ 再对两个对角坐标作互逆的正缩放。

证明 (2)。端点矩阵与[一访公式 (2)](../tensor/cut.md#原格点恒等式)给出
$$
   H\mathbb E [s_i^*D_{uv}]
      =h_i^2 h_uh_v\langle z_i^2\bar z_u\bar z_v\rangle
      =2 h_i^2 J_i(u,v).
$$
另一方面 $H\mathbb E D_{iu}D_{iv}$ 读的是 $h_i^2 h_uh_v\langle |z_i|^2z_u\bar z_v\rangle$。取实轴 $X'_u=\sqrt2s_u^1$。$|z_i|^2-2/N$ 对应无迹矩阵 $\operatorname{diag}(1,1,0,\ldots,0)-(2/N)I_N$，在第一轴值为 $1-2/N$。同一公式给
$$
       H\mathbb E D_{iu}D_{iv}
          =h_i^2\left[\frac2N K_{uv}
                       +\left(1-\frac2N\right)J_i(u,v)\right].
$$
相减即得 (2)，允许 $u=v$ 或碰到标记。这里不需要降一阶后恢复全部矩阵律，也允许五分量或七分量以上。

## 沿一座小盒取点

给一张非负表 $p$，$K(p,p)>0$。写
$$
      \delta=\frac{K(p,1)}{\sqrt{kK(p,p)}} ,
      \qquad a_p=\sum_i p_i a_i,\qquad
       l_p=\sum_i p_i d_i/a_p .
$$
下文用 $a_p^2$ 偏置矩阵样本再归一，记期望 $\mathbb E_p$。$a_p=0$ 部分不参加。给定矩阵，$l_p$ 也是先按 $p_i a_i/a_p$ 取点再读 $l_i$ 的均值。有
$$
 \boxed{\begin{aligned}
    \|\mathbb E_p(l_p\otimes l_p)-K/k\|_{\rm TV}
         &\le 2\delta+\delta^2,\\
   \mathbb E_p\sum_i\frac{p_i a_i}{a_p}
                               \|l_i-l_p\|_{\rm TV}^2
         &\le C\delta^2.
 \end{aligned}}                                                      \tag{3}
$$
总变差距离按最大事件差。第一项中的两份是给定矩阵后**独立**取样，左侧上界不随点数增加。

确实 $H\mathbb E [a_p^2 l_p(u)l_p(v)]$ 与 $K(p,p)K_{uv}$ 的差绝对值至多
$$
          2\sqrt{K(p,p)K_{uv}K(p,u)K(p,v)}+K(p,u)K(p,v)
$$
由[四点的正半定差 (1)](../../continuity/cut.md#两个交叉配对)，用 $hp$ 和 $h_u e_u$ 作固定的同号两腿，另一组取 $hp$ 和 $h_v e_v$。对 $u,v$ 求和并用 Cauchy，得到除以 $kK(p,p)$ 后的绝对和至多 $2\delta+\delta^2$。重新归一的差至多另付同一绝对和，得到首行。另在 $u,v$ 先合为同一个总窗再用上述四点界，得
$$
        H\mathbb E a_p^2\ge (1-\delta)^2 kK(p,p),\qquad
        H\mathbb E D(p,p)\le4 K(p,1)^2 .
$$
设 $b_i=a_i n_i$，$n_p=b(p)/a_p$。由 $l_i(j)=a_j(1-n_i\cdot n_j)$，逐样本有
$$
 \sum_i\frac{p_i a_i}{a_p}\|l_i-l_p\|_{\rm TV}^2
       \le \frac14\sum_i\frac{p_i a_i}{a_p}|n_i-n_p|^2
       \le \frac{D(p,p)}{4a_p^2}.
$$
在 $\delta\le1/2$ 用上式比较期望，大于 $1/2$ 直接用一，得次行。

## 临界点的两个尺度

在[端点矩阵](contact.md)的临界图上取同一 $h_i^R$ 作为本页的 $h_i$，不要求 W。只假定 $3/2<\rho<2$ 的宽二荷纪录，先取热力学极限。对任意 $p\ge0$，$K(p,p)>0$，支撑直径不超过 $r$，$1\le r\le R$，有
$$
                 \delta\lesssim \sqrt{r/R}.
$$
由[普通增长](../twoplane/regular.md#结论)，$k\asymp1$，$\max_i\sum_j G_{ij}h_j\lesssim\sqrt{g_R}$。而 $G_{uv}\ge g_{3r}\gtrsim (R/r)g_R$ 在此支撑内成立。这里[轴向比较 (6)](../../continuity/prediction.md#逐点的尺度比较)的证明只用单分量在六个镜面的反射平方、轴向单调和零磁化混合，适用于所取的[周期极限](../../continuity/sphere.md)，固定倍率处也可用上述纪录。这就给出 $\delta$ 的估计。

对一格点 $i$ 且 $h_i>0$，还可按 $p=e_i$ 得
$$
 \boxed{\qquad
      \|\mathbb E_{e_i}(l_i\otimes l_i)-K/k\|_{\rm TV}
                    +\mathbb E_{e_i}(1-|n_i|^2)
                            \lesssim_\epsilon R^\epsilon b_R .
          \qquad}                                                   \tag{4}
$$
事实上 $q=\sum_{u,v}J_i(u,v)/k$ 满足 $q\lesssim_\epsilon R^\epsilon b_R$，由[共同体窗 (3)](../returnpath/triangle.md#三个零方向)及纪录 $B_R\lesssim b_R$。按 (2)，第一项至多为 $(N/2-1)q/[1+(N/2-1)q]$，第二项恰为 $Nq/[1+(N/2-1)q]$。这允许 $i$ 在总窗内逐格选定，选择在取样以前完成。对格点后选尚须控制重权本身。

(3) 用归一化的两端，不把一份矩阵样本里的行 $l_i$ 认作给定真桥历史的终端分布。(2) 若要改成同一条桥上多处同时留取的说法，还需新的配对信息。
