# 普通桥删时后每一阶磁矩的损失

**研究推导，待复核。** 先在有限零场铁磁 XY 图，取任意非负边强。记 $C(P)$ 为整数荷表的归一化 Fourier 矩，下文点名表示单位正荷，$G(i,j)=C(i-j)$。外腿带标签，允许同点。$\mu_{ab}$ 是总量 $G(a,b)$ 的普通复桥，$T$ 为整条桥的实际时间，$0\le q\le1$ 表各点剩余的平方振幅。写 $C_q(P)$ 时每条边强乘两端的 $\sqrt q$，每枚外腿也各付一份 $\sqrt q$，异号腿同点时仍保留全部外腿因子。

## 保留同号两枚远腿

设 $P=\sum_{i\in I} i-\sum_{j\in J} j$，其中 $I,J$ 为有标签的位置表，长度相同。对任意可依赖整条桥的 $q\in[1-T,1]$，有
$$
 \boxed{\quad
 0\le \int\!\big[C(P)-C_q(P)\big]\,d\mu_{ab}
      \le\sum_{i\in I,j\in J} C(a+b-i-j)\,C(P-i+j).
 \quad}                                                           \tag{1}
$$
右端第一个因子中两枚远腿保持同号。特别地，$P=i-j$ 时只须付 $C(a+b-i-j)$。

先按 Ginibre 降到 $q=1-T$。按[同图指定连接](../../large-charge/rejoining.md#只披露首链)，$\int C_{1-T}(P)d\mu_{ab}$ 正是 $C(P+a-b)$ 中 $a,b$ 两标签互配的质量。将这一条桥反向可见它也是 $C(P-a+b)$ 中 $b,a$ 互配的质量。另一方面，实余弦的 Ginibre 不等式给
$$
           C(P)G(a,b)\le \tfrac12[C(P+a-b)+C(P-a+b)] .
$$
所以只须估计右侧 $a,b$ 未互配的部分。在第一张表中，若 $a$ 配 $j$ 且 $i$ 配 $b$，将第二条桥反向。两条指定桥变成 $a,b$ 去往 $j,i$ 的配对。其余标签不变，所有步权、共用时间单纯形及最终的真空配分比相同。先抽两条指定桥，再将余表 $P-i+j$ 的矩用 Ginibre 放大至原图。对两条指定桥放开配偶要求即得到 (1) 中相应项。第二张表交换 $a,b$ 后相同。

另有一条有限图公式。置 $G_q(u,v)=C_q(u-v)$，在 $G_q(u,v)>0$ 时有
$$
 \begin{aligned}
  &\left|\frac{C_q(P+u-v)}{G_q(u,v)}-C_q(P)\right|\\
  &\hspace{12mm}\le
       \sum_{i\in I,j\in J}
       \frac{G_q(u,j)G_q(i,v)+G_q(v,j)G_q(i,u)}
                         {G_q(u,v)}\, C_q(P-i+j).
 \end{aligned}                                                     \tag{2}
$$
确实对于正差用上面的指定连接，$u,v$ 互配的部分至多 $G_q(u,v) C_q(P)$，剩余两路逐路放大即可。负差由 Ginibre 转给反号插入 $v-u$ 的正差。这个推导对给定的 $q$ 逐份成立，带荷比值不必是概率期望。

## 小盒全表的求和

回到[普通超一次增长 (1)](after.md)下的三维最近邻 $\beta_\chi$ 自由 XY。固定 $0<\delta<C$，两远点 $a,b$ 距 $o$ 均在 $[\delta R,CR]$。取 $s\le \delta R/32$，$B_s=Q_s(o)$。设 $\mathcal E_s(q)$ 为比较原图和余图的下式，
$$
 \mathcal E_s(q)
   =\sum_{k\ge1}\frac{1}{(k!)^2(s^3\sqrt{a_s})^{2k}}
      \sum_{I,J\in B_s^k}\big[C(I-J)-C_q(I-J)\big].
$$
$I-J$ 仍指带全部标签的和差。所有项非负。同时记 $\mathcal E_s(q;u,v)$ 为将方括号换成 (2) 左侧的同一求和。则
$$
 \boxed{\begin{aligned}
   \mathbb E_{ab} \mathcal E_s(q)&\lesssim b_R/b_s
                         &&(1-T\le q\le1),\\
   \mathcal E_s(q;u,v)&\lesssim
     \frac{a_R}{X_s G_q(u,v)}\sum_{i\in B_s}G_q(u,i)
                         &&(|v-o|\ge\delta R,\ G_q(u,v)>0).
 \end{aligned}}                                                    \tag{3}
$$
第一行 $\mathbb E_{ab}$ 表按二点归一的普通桥。第二行的 $u$ 任意，没有对 $q$ 的生成方式作要求。可以将各个 $k$ 的系数再乘 $A^{2k}$，常数允许依赖固定的 $A<\infty$。

证明第一行时由[一端裂腿 (3)](../pole/history.md#结论)，
$$
             C(a+b-i-j)\lesssim a_R^2 d_R/d_s
                      \qquad(i,j\in B_s).
$$
余下 $k-1$ 对作复 Wick，求和至多 $(k-1)![C_1s^6 a_s]^{k-1}$。两个未求和的近腿付 $O(s^6)$，远桥总量至少 $c a_R$，于是对 $k$ 求和只需
$$
   \frac{a_R d_R}{a_s d_s}
         \sum_{k\ge1}\frac{k^2(k-1)! C_2^k}{(k!)^2}
                           \lesssim b_R/b_s.
$$
在 (2) 上同样求和，保留一条 $G_q(u,i)$ 或 $G_q(u,j)$，另一条逐点付 $C_3 a_R$，即得第二行。所有上界可先在充分大有限自由盒中使用，原图的矩用全格放大，$\mathcal E_s(q)$ 第一项中的 $C$ 也可在穷竭后换成全格值。

$\mathcal E_s$ 同时控制各个固定阶、逐腿系数受盒单位控制的任意带号磁测试的矩差，也控制有界个这类线性窗在紧参数集上的指数矩差。实际使用时可在看到删时图后选择测试。这里没有给出任意精度下整份格点角的总变差界。
