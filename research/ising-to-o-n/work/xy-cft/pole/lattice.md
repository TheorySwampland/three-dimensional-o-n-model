# 任意两枚近腿对应的原格点态下界

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。只假设[普通超一次增长及无高斯子列](history.md#结论)。因此对 $1\le l\le s$，
$$
                c l/s\le d_s/d_l\le C(l/s)^\epsilon ,
         \qquad d_s=b_s/a_s,\quad \epsilon>0 .
$$
所有固定倍率处 $G\asymp a_s$，$b$ 固定倍可比。$F(P,Q)=C(P-Q)$，$P,Q$ 各两枚正标签。取最大范数。

## 结论

有 $c_0>0$ 使 $l=1\vee|z-w|$，$s=|x-z|$，$R=|y-z|$，$l\le c_0s$，$s\le c_0R$ 时，
$$
            \boxed{\qquad
              F(z+w,x+y)\asymp a_R b_s/d_l .
                  \qquad}                                          \tag{1}
$$
同时允许 $l$ 固定或随外尺度任意增长，且四枚标签的位置都不必平均。上界已有[单端裂腿 (3)](history.md#结论)。这里证下界，关键在将外腿的一处小量传给所有方向，然后在内团上使用没有逐段倍数损失的三角不等式。

## 移动外端

平移至 $z=0$，令 $P=0+w$。考虑 $l/s\to0, s/R\to0$ 的一列。若某一组 $x,y$ 使 (1) 的比值趋零，则对任意固定 $0<c<C$，在 $cs\le |a|\le Cs$，$cR\le |v|\le CR$ 上，
$$
               F(P,a+v)=o(a_R b_s/d_l)                              \tag{2}
$$
一致成立。首先可自由移动较远的 $y$，因为[三角式 (3)](split.md#裂腿三角和短段)给
$$
    \left|\frac{F(P,a+y)}{G_{0a}G_{0y}}
            -\frac{F(P,a+v)}{G_{0a}G_{0v}}\right|
       \le \frac{F(P,y+v)}{G_{0y}G_{0v}}
       \lesssim d_R/d_l=o(d_s/d_l).
$$

固定较远的 $y$。若有另一枚腿 $b$，$|b|\asymp s$，满足 $F(P,b+y)\gtrsim a_R b_s/d_l$，则所有 $a$ 都有同阶下界。此处用[移动普通端](../../embedding/association/harmonic-move.md#用背景开迹填回目标)的方法，在两个尺度中保留 $d_l$。首先 $a$ 离 $b$ 在小固定倍 $s$ 内时，结论由同一三角和
$$
   \frac{F(P,a+b)}{G_{0a}G_{0b}}
      \lesssim (d_s/d_l)(d_s/d_{1\vee |a-b|})
$$
立即得到。右边的第二因子可取任意小。否则设 $|a-b|\gtrsim s$，在 $b$ 的上述好邻域中取 $|E|\gtrsim s^3$ 的小盒 $E$，离 $a,b,0$ 都还有固定倍 $s$。

写 $B=P-b-y$，取背景核 $D_{ij}=C(B-i+j)/C(B)$。则 $D_{ub}\asymp1$ 于 $u\in E$，且
$$
      D_{au},D_{ua}\asymp a_s,\qquad
      D_{uh}\lesssim a_s+G_{uh}\qquad(u,h\in E).                    \tag{3}
$$
为证上界，在 $B-i+j$ 和 $0-b$ 间从 $w$ 作差向交换，得
$$
 G_{0b} C(B-i+j)
   \le C(0-b-i+j)F(P,b+y)+C(0-b-y+j)F(P,b+i).
$$
取 $i,j$ 在 $E\cup\{a\}$ 内。用普通 Wick，第一份四点至多 $C a_s(a_s+G_{ij})$，另一份至多 $C a_s a_R$。又 $F(P,b+i)\lesssim a_s b_s/d_l$，除去分母即得上界。由[双副本乘积下界](../../infrared/charged.md#证明)有 $D_{au}D_{ua}\ge G_{au}^2$，故有 (3)。

对[背景开迹 (1)](../../switch/background.md#定理)计 $E$ 中被访点数，得到
$$
        (a_s |E|)^2\lesssim
        \left(\sum_{u\in E}D_{au}D_{ub}\right)^2
        \le 4 D_{ab}\sum_{u,h\in E}D_{au}D_{uh}D_{hb}
        \lesssim D_{ab}(a_s |E|)^2 .
$$
最后一步用 $X_{Cs}\lesssim s^3 a_s$。故 $F(P,a+y)\gtrsim F(P,b+y)$，与原来的小量不相容。这样得到 (2)。

## 内团的格子位移

若 (1) 的结论不成立，便可取上一节所说的反例列。$w=0$ 时[无穷远三角](../drift/cone.md#小锥和两端)和 $t(x)\asymp d_s\gg d_R\asymp t(y)$ 已给矛盾，故可取 $l=|w|\ge1$。固定任意大的整数 $L$。由 (2) 和同时平移、带号坐标置换，对任一带号置换 $U$ 和 $u\in Q_{10L l}$ 都有
$$
                    F(u+(u+Uw),a+v)=o(a_R b_s/d_l)
$$
对所给外域一致成立。这里 $u+(u+Uw)$ 表示位置 $u$ 与位置 $u+Uw$ 的两枚标签。事实上只要把平移和旋转移给两外端，仍在固定倍率范围内，因为 $L l/s\to0$。

任一轴向位移 $2l e_i$ 都是两个这样的 $Uw$ 的和。把一个最大坐标放到第 $i$ 轴并取正号，再把另两个坐标同时反号即可。故任意 $u,u'\in Q_{L l}$ 可用 $O(L)$ 个这样的步和末尾一段长至多 $2l$ 的位移相连，经过的点留在 $Q_{10L l}$ 内。
在共同锚点 $a$ 的裂腿三角下，前面每一段在 $a_R b_s/d_l$ 单位都是小量，末段用单端上界至多付固定常数。此处各内点对 $a$ 的普通二点均与 $a_s$ 可比。因此
$$
           \limsup\sup_{u,u'\in Q_{L l},\,a,v}
                  \frac{F(u+u',a+v)}{a_R b_s/d_l}\le C_1 ,
$$
$C_1$ 不依赖 $L$。再用以 $u$ 为锚点、$v$ 为中间点的外端三角，$a,a'$ 都在 $s$ 壳时得到
$$
           \limsup\sup_{u,u'\in Q_{L l},\,a,a'}
              \frac{F(u+u',a+a')}{a_s b_s/d_l}\le C_2 .
$$
但在内盒取半径同阶 $L l$ 的概率窗，在 $s$ 壳内取半径小固定倍 $s$ 的概率窗，由[两团平均下界 (2)](../exact.md#结论)，平均读数至少为
$$
       c\,\frac{b_s^2}{d_{L l}d_s}
             = c\,\frac{a_s b_s}{d_l}\frac{d_l}{d_{L l}}
             \gtrsim L^\epsilon a_s b_s/d_l .
$$
取与所给半径可比的二进内盒，在 $s$ 壳内可选二进轴向间隔。常数与 $L$ 无关，因所有半径都是统一近纪录。取 $L$ 充分大矛盾。这证明 (1)。
