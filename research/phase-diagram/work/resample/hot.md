# 喷洒温差所要求的高磁化点密度

研究推导，待复核。取[冻结盒](box.md)的一维内子空间，即固定第一坐标绝对值 $r_i$ 后做符号 Ising。以下改变符号耦合时不改记录律。记有限自由图上键强 $t r_i r_j$、场 $h r_i$ 的符号均值为 $m_i^r(t,h)$，未乘 $r_i$。

## 结论

固定有限 $N\ge2$，三维最近邻，$\beta\in\mathcal D_N$，$m_*(\beta)=0$。取外盒 $Q_R$ 和[式 (1)](box.md#结论)中的 $\zeta>0$，记 $V=|Q_R|$，$X_l$ 是原零场点积在 $Q_l$ 上的和。存在常数 $c_0,c>0,K<\infty$。对任意 $0<s\le1$ 写 $\epsilon_s=c_0\sqrt s$。则在原逆温 $\beta$ 的任意外自旋下，以至少 $1-\exp(-cR^{2+\epsilon})$ 的概率，对**所有** $s$ 和 $l_0\le l\le R^\zeta$ 同时有
$$
 \boxed{\qquad
      \frac1V\sum_{i\in Q_R} r_i\,
       \mathbf1_{\{m_i^r(\beta+s,K\epsilon_s/X_l)>\epsilon_s\}}
             \ge \frac{c}{\sqrt{l^3X_l}} .
        \qquad}                                                       \tag{1}
$$
常数与原记录的外自旋、$s$ 无关。零场原模型在任意 Gibbs 态下，几乎处处所有充分大盒也有 (1)。

令 $\pi$ 为原零场平移不变态，$\bar m_i^r(t,h)$ 为冻结符号图带场的全格自由极限。对每个固定 $s>0$，$s\le1$，有
$$
   \boxed{\qquad
      \lim_{h\downarrow0}h^{-2}\,
             \pi\{\bar m_0^r(\beta+s,h)>\epsilon_s\}=\infty .
         \qquad}                                                      \tag{2}
$$
在 XY 可把该概率下估为 $c_s h^p$，其中某个 $p<3/2$。这里要求的是给定记录后**一个固定水平**以上的均值。即使另有平均磁化的场强幂下界，也不能直接由其推出 (2)。此式仍可能与几乎每份记录零场无序并存。

## 删去高磁化点后的整个行和

先在最大度六的任意有限图上，取 $0\le r_i\le1$，记 $t_1=\beta+s$，$0<h\le1$。令
$$
   D=\{i:m_i^r(t_1,h)>\epsilon_s\},\qquad U=D^c.
$$
在 $U$ 诱导图上取自由零场符号二点 $G_U^r(i,j;t)$。有
$$
   \boxed{\qquad
      \max_{i\in U}\sum_{j\in U}G_U^r(i,j;\beta+s/2) r_j
                         \le 2\epsilon_s/h .
      \qquad}                                                        \tag{3}
$$
空图约定左边为零。这里取最大值是对单张图做的，无须平移性。

证明用 [Aizenman–Barsky–Fernández 的双流方法](https://webspace.science.uu.nl/~ferna107/papers/_87_ABF_JSP.pdf#page=14)。写一份所需的非齐次符号版本。暂用 $J_{ij}$、$H_i$ 表示非负内键及场，$m_i$ 为均值，$C$ 为截断二点。对每个 $x$，
$$
       m_x\le \sum_y H_y C_{xy}+m_x^3+
               \sum_{(u,v)} J_{uv}m_v^2\partial_{J_{uv}}m_x .       \tag{4}
$$
末项按两个方向各计一次。

为说明 (4)，对任意分割 $S,U'=S^c$ 有
$$
      m_x\le \mathbf1_{\{x\in S\}}m_x+
       \sum_{y\in U'} H_y G_{U'}(x,y)
            +\sum_{u\in U',\,v\in S} J_{uv}G_{U'}(x,u)m_v ,         \tag{5}
$$
$G_{U'}$ 为只留 $U'$ 的自由零场二点，图外端点取零。这是[第一次进入障碍的单路分拆](../disorder/obstacle.md#单份路径的权)在符号先验上的写法。具体地，$2n$ 条同色腿的单点矩为一，每份配对得 $w_n=1/(2n-1)!!$，故该文式 (2) 仍以 $\nu=1/2$ 成立。沿指定前缀抽去所用的配对，剩下各点振幅独立缩小，乘削弱后与原图的配分比。由 Griffiths，后续均值不超过 $m_v$，前段仅在 $U'$，删掉跨界作用和场只会增大该配分比。按终止于内部场腿或首次越界求和即得 (5)。

现在把场接到鬼点 $g$，取两份独立无源整数流，$S$ 为合并支撑图中连到 $g$ 的物理点集。记 $Z_A$ 为奇点表 $A$ 的流总权，$Z=Z_\varnothing$，重复奇点按对消处理。切换用的是给定合并多重图后，沿任选一条连通两点的路逐副本交换归属，切换前后同一合并图的编号数相等。由此
$$
 \Pr(x\in S)=m_x^2,\qquad
 \mathbb E G_{U'}(x,y)=C_{xy},\qquad
 \mathbb E[\mathbf1_{\{v\in S\}}G_{U'}(x,u)]
                               \le m_v\partial_{J_{uv}}m_x .         \tag{6}
$$
第一式切换 $x,g$。第二式固定鬼分支后，在其补上给第一份加 $x,y$，得到源表 $(xy,\varnothing)$ 且 $x$ 不连 $g$ 的权除以 $Z^2$，连到的部分切换后为 $m_xm_y$。最后一式同样先加 $x,u$，再切换 $v,g$，得到源表 $(xuvg,vg)$ 且 $x$ 不连 $g$ 的权除以 $Z^2$。若 $x=v$，原左侧即为零。否则固定 $x$ 所在完整分支，$u$ 同支，$v,g$ 在余图。在余图上第二份改为无源，原权与新权之比为余图 $v,g$ 的二点，至多 $m_v$。所得 $(xuvg,\varnothing)$ 中 $x$ 不连 $g$ 的质量恰是 $\partial_{J_{uv}}m_x$，这是把相连部分切换后扣掉 $m_x\langle\sigma_u\sigma_v\rangle$。故 (5) 平均给出 (4)。

回到 $U$ 内，取 $J_{ij}=t r_i r_j,\ H_i=u r_i$。令 $M(t,u)=\max_{i\in U} m_i(t,u)$。在 $t=t_1,u=h$，删点只降均值，所以 $M\le\epsilon_s$。沿 $\lambda\ge0$ 令
$$
     u=h e^{-\lambda},\qquad t(0)=t_1,\qquad
     t'(\lambda)=-2 t_1 M(t,u)^2 .
$$
有限图上 $M$ 局部 Lipschitz，解在降至 $\beta+s/2$ 前存在。每一处达到最大值的函数均由 (4) 满足
$$
              \frac d{d\lambda}m_i(t,u)\le -M+M^3 .
$$
因此 $M$ 的沿线导数几乎处处有同样上界。取 $c_0$ 使 $\epsilon_s\le1/2$，则 $M\le\epsilon_s e^{-\lambda/2}$。总温差至多 $2(\beta+1)\epsilon_s^2<s/2$，故可走到无穷。再由 $(e^\lambda M)'\le M^2(e^\lambda M)$ 得 $M\le2\epsilon_s e^{-\lambda}$。比较到固定 $\beta+s/2$ 并在 $u\downarrow0$ 取导数即得 (3)。

## 用实际冻结盒迫出高点

原图上第二次试验的场另取 $u r_i$。对上面固定的 $D$，把 (5) 用到 $t=\beta$，在 $x$ 处乘 $r_x$ 再求和。用 (3)、$0\le m_v\le1$ 及度数上界，得到
$$
        M_B^r(\beta,u)
             \le \frac{2\epsilon_s}{h}\,u+
                 (1+12\beta\epsilon_s/h)
                  \frac{\sum_{i\in D}r_i}{|B|} .                   \tag{7}
$$
这里 $M_B^r$ 是[盒平均带振幅磁化](box.md#真零场记录上的冻结压强和任意边界下的磁化率下幂)。在该文 (1) 给出的同一高概率事件上，取
$$
                    u=(l^3 X_l)^{-1/2},\qquad h=K\epsilon_s/X_l .
$$
左侧至少是 $c u X_l$。先取 $K$ 足够大吸收首项，再取 $l_0$ 大使 $h\le1$ 及 $X_l\ge K$，即给 (1)。这里只需从冻结盒下界选取有限个 $l$，无需对所有 $s$ 取并。

对 $\pi$ 平均，有限图的 $m_i$ 随图增大，故平移性及 $R\to\infty$ 给
$$
       \pi\{\bar m_0^r(\beta+s,K\epsilon_s/X_l)>\epsilon_s\}
                                       \ge c(l^3 X_l)^{-1/2}.
$$
在相邻二进 $l$ 之间，$X_{2l}\le C X_l$。故对每个充分小的 $h$ 可取 $h\asymp_s1/X_l$ 且 $h\ge K\epsilon_s/X_l$。将下界除以 $h^2$，至少为 $c_s(X_l/l)^{3/2}\to\infty$。XY 下 $X_l\gtrsim l^A$ 对某个 $A>3/2$ 成立，见[全尺度下幂](../../../ising-to-o-n/work/xy-cft/growth.md)。这时可取 $p=1/2+3/(2A)$。
