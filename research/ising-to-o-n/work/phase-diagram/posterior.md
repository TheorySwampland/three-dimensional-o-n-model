# Q1　只观测边差后的平均条件方差

沿用[三次谐波](cubic.md)的记号。原零场周期律逆温为 $\beta$，取 $0<t\le1$，
$$
             y=tDs+\sqrt t\,g,\qquad y\sim\eta_{\beta,t}.
$$
给定记录的后验律即逆温 $\beta+t$、场 $D^{\mathsf T}y$ 的模型。记 $m_y$ 为后验自旋表均值，$C_y$ 为整个自旋表的后验协方差矩阵。

## 一　算子界

固定 $N$ 和正紧逆温区间。存在与盒宽、$t$ 无关的 $C$，使
$$
                \boxed{\quad \mathbb E C_y\preceq C t^{-3} I .\quad} \tag{1}
$$
特别地，后验全盒均值 $F(y)=V^{-1}\sum_i(m_y)_i$ 满足
$$
     0\le\langle |M|^2\rangle_\beta-\mathbb E|F(y)|^2
                =\mathbb E|M-F(y)|^2\le\frac{CN}{Vt^3}.             \tag{2}
$$
(1) 包括梯度没有直接测到的常数方向，也不要求原模型磁化率有限。

## 二　块内重构

给 $y/t$ 另加独立辅助高斯，拆成三份给定 $s$ 后独立的 $Ds+\sigma g_j$，$\sigma^2=3/t$。具体是取三份新标准高斯减去它们的均值，再乘 $\sigma$ 加到 $y/t$ 上。用这种额外随机化得到的任何估计器的均方误差都是后验均值误差的上界。

取整数 $R\asymp t^{-2/3}$，$R\ge4$。若 $L<2R$，平凡界 $C_y\preceq VI$ 已够。否则沿各轴分成宽在 $[R,2R]$ 的区间。记块为 $B$，$|B|\asymp m=R^3\asymp t^{-2}$，块均值 $u_B$。

由第一份记录在各块内最小二乘估计 $w_i=s_i-u_B$，记结果为 $\widehat w_i=w_i+\epsilon_i$。误差协方差是 $\sigma^2$ 乘块自由边界 Laplace 算子伪逆。算子范数至多 $CR^2/t$，每点方差至多 $C/t$。确实每轴宽 $l$ 的归一化余弦基在点 $x=0,\ldots,l-1$ 取值为常数 $1/\sqrt l$ 或 $\sqrt{2/l}\cos(\pi k(x+1/2)/l)$，特征值 $4\sin^2(\pi k/(2l))$。取乘积后，对角和用
$CR^{-3}\sum_{0<|k|\le4R} R^2/|k|^2\le C$。此估计也适用于相邻两块的并，常数略改。

每块选 $m_B\asymp m$ 条顶点不交的内部定向边 $ab$，记 $d=s_a-s_b$。单位长度给出
$$
                 dd^{\mathsf T}u_B=\tfrac12 d|d|^2-dd^{\mathsf T}w_a.
$$
第二份记录在此边为 $z=d+\sigma g_2$。用
$$
 Q_z=zz^{\mathsf T}-\sigma^2I,\qquad
 b_z=\tfrac12 z(|z|^2-(N+2)\sigma^2)
$$
分别无偏估计 $dd^{\mathsf T},d|d|^2/2$。令
$$
       \widehat A_B=m_B^{-1}\sum Q_z,\quad
       \widehat b_B=m_B^{-1}\sum(b_z-Q_z\widehat w_a),\quad
       P_B=I-\lambda\widehat A_B.
$$

有固定 $\lambda,c>0$ 使
$$
 \begin{aligned}
 \mathbb E[|\widehat b_B-\widehat A_B u_B|^2\mid s]
                &\le C/(mt^3),\\
 \mathbb E[P_B^{\mathsf T}P_B\mid s_{B^c}]
                &\preceq(1-c)I .                                    \tag{3}
 \end{aligned}
$$
第一式中，不含 $\epsilon_a$ 的部分是独立中心项的平均，每项二阶矩至多 $Ct^{-3}$。含 $(Q_z-dd^{\mathsf T})\epsilon_a$ 的部分利用第二份噪声在不同边上独立居中及 $\mathbb E|\epsilon_a|^2\le C/t$，同样得所需上界。余下 $dd^{\mathsf T}\epsilon_a$ 的平均由第一份误差的算子范数给 $CR^2/(mt)\le C/(mt^3)$。

第二式中，单点给定其余自旋的密度相对均匀先验有一致正下界，因此给定块外后每个 $dd^{\mathsf T}$ 的均值至少 $c_0 I$。又因独立噪声和 $|d|\le2$，
$\mathbb E[\widehat A_B^2\mid s]\preceq C(1+1/(mt^2)) I\preceq C'I$。展开平方取固定小 $\lambda$ 即得。

## 三　跨块传播和算子范数

沿第一坐标把每行的 $l$ 块排成环，$B'$ 表示后继。第三份记录在相邻两块的并上最小二乘估计 $u_B-u_{B'}$，记为 $\widehat c_B$，条件无偏，均方误差至多 $CR^2/(mt)$。为使不同 $B$ 使用的噪声独立，按环边至多三种正常着色将第三份记录再拆成三份，分别供同色边使用。$l=2$ 的两个方向也用不同份。此举只改变方差常数。

从每个起点 $B$ 各自展开一整圈，末端用零，递推规则为
$$
   \widehat u_B=\lambda\widehat b_B+P_B(\widehat c_B+\widehat u_{B'}).
$$
令 $B_j$ 为第 $j$ 个后继，$B_0=B$，
$P_{B,[j]}=P_{B_0}\cdots P_{B_{j-1}}$。则展开为
$$
 \widehat u_B-u_B=\sum_{j=0}^{l-1}P_{B,[j]}Z_{B_j}-P_{B,[l]}u_B,\quad
 Z_B=\lambda(\widehat b_B-\widehat A_Bu_B)
                    +P_B(\widehat c_B-u_B+u_{B'}).
$$
给定自旋，$(P_B,Z_B)$ 在不同块间独立，$\mathbb E[Z_B\mid s]=0$ 且 $\mathbb E[|Z_B|^2\mid s]\le C/(mt^3)$。不要求同一块内两者独立。特别地 $Z_B$ 中跨块的误差只含噪声，未保留后继块的自旋。

给定确定性块向量 $a_B$，估计 $\sum_B a_B^{\mathsf T}(\widehat u_B-u_B)$ 的二阶矩。固定 $j\le l/2$，每行选两处距离尽可能相等的切口。任一从 $B$ 到 $B_j$ 的 $j$ 步区间至少不跨其中一处，按可用切口分两组。在每组按切开的直线顺序，终点不同的加数在给定自旋后正交，因为较晚终点的 $Z$ 居中且其噪声未被较早项或自身的前段乘积使用。不同的行也正交。对单项，先用 (3) 从最外块逐块积分，每次其余乘积和终点误差只用别块自旋及噪声，故
$$
  \mathbb E |P_{B,[j]}Z_{B_j}|^2
                       \le (1-c)^j C/(mt^3).
$$
由此该层总和的均方根至多
$C(1-c)^{j/2}(\sum_B|a_B|^2)^{1/2}/\sqrt{mt^3}$。
对 $j>l/2$，直接按 Cauchy 求和，多损失至多 $Cl^{3/2}$，因总块数为 $O(l^3)$，可由指数衰减吸收。对末项用
$|P_{B,[l]}u_B|^2\le\operatorname{tr}(P_{B,[l]}^{\mathsf T}P_{B,[l]})$
先消去 $u_B$，其期望至多 $N(1-c)^l$，故同样足够。由三角不等式，
$$
       \mathbb E\left|\sum_B a_B^{\mathsf T}(\widehat u_B-u_B)\right|^2
             \le \frac C{mt^3}\sum_B|a_B|^2 .
$$
取 $a_B=\sum_{i\in B}f_i$，用 $\widehat s_i=\widehat w_i+\widehat u_B$ 估计 $s_i$。加上第一份的算子界 $CR^2/t\le Ct^{-3}$，就对任意确定性 $f$ 得到 (1)。

## 四　后验磁化的梯度和记录的方差不等式

现在固定原温度 $\beta$，让 $u$ 作为观测强度。定义
$$
 F_u(y)=\langle M\rangle_{\beta+u,D^{\mathsf T}y},\qquad
 \widetilde F_u(x)=F_u(\sqrt u\,x),\qquad
 \widetilde\eta_u=\operatorname{Law}(\sqrt u Ds+g).
$$
有
$$
 \boxed{\quad
  \int_t^{2t}\mathbb E_{\widetilde\eta_u}
     \|\nabla\widetilde F_u\|_{\rm HS}^2\,\frac{du}{u}
                          \le\frac{CN}{Vt^3},\qquad 0<t\le1/2 .
          \quad}                                                     \tag{4}
$$

为证此式，把 $y_u=uDs+W_u$ 取在同一布朗运动上，$W$ 与 $s$ 独立。给定 $y_u$ 后过去的桥与 $s$ 独立，故 $F_u(y_u)$ 是关于记录历史的有界连续鞅。其二次变差迹为 $\|\nabla F_u(y_u)\|_{\rm HS}^2 du$，这是在含 $s$ 的较大滤过下直接用 Itô 公式得到的路径恒等式。因而左边恰为
$\mathbb E|F_{2t}(y_{2t})|^2-\mathbb E|F_t(y_t)|^2$，由 (2) 即得。

令 $\mathcal P_u$ 为 $\widetilde\eta_u$ 的最优 Poincaré 常数，即标量方差不超过 $\mathcal P_u$ 乘平均梯度平方。因原律整体反号对称，$\widetilde F_u$ 均值为零。若 $\beta$ 有序，$Vt^3\to\infty$，则充分大体积时，(2) 保证对所有 $u\in[t,2t]$ 有 $\mathbb E|\widetilde F_u|^2\ge m_*(\beta)^2/2$。于是
$$
       \int_t^{2t}\frac1{\mathcal P_u}\frac{du}{u}
              \le \frac{2CN}{Vt^3m_*(\beta)^2}.                      \tag{5}
$$
特别在该区间至少一半的对数测度上，$\mathcal P_u$ 至少为 $c Vt^3m_*^2$。虽然给定记录之后的平均线性涨落有 (1)，记录边缘本身已具有很大的方差与梯度平方之比。

在 (4)–(5) 中消去的是同一批自旋逐渐被观测时的误差。[同一角积分](cubic.md#四换成同一球面上的角积分)要求固定后验逆温，原逆温随观测强度一起变。此时上面的过程不再是同一个鞅，尚缺记录边缘重分配的估计，不能从 (4) 推出 Q1。
