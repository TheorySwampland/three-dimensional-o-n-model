# 两枚指定标签可以同时交换

**研究推导，待复核。** 对有限零场铁磁 $O(N)$ 球面模型，固定任意 $2\le N<\infty$，采用[带背景荷交换](../../large-charge/labelexchange.md)的带号标签。其同点抽取式中的两枚腿可以在**不同点**。下面只用非负四标签三角和已有的单标签交换，不使用增边单调性。

## 一个标签权引理

令 $A,B$ 不交，各有 $k\ge2$ 枚标签，$w$ 是 $A\cup B$ 的所有 $k$ 元子集上的非负权。设固定 $k-2$ 元子集后，任意另四个标签的三种划分对应的权乘积满足三角不等式。设对任意两份等大表交换一枚指定标签的上界成立，即
$$
       w(S)w(T)\le C_k\sum_{j\in T\setminus S}
                w(S-i+j)w(T+i-j),\qquad i\in S\setminus T .
$$
这里 $|S|=|T|=k$，共同部分保持不变。四标签三角已蕴含此式，可取 $C_k=2^{(k-2)_+}$，见[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)。则对任意两枚不同的 $i,h\in A$，
$$
    \boxed{\quad
       w(A)w(B)\le 4(k-1)^2 C_k^2
              \max_{\substack{j,l\in B\\j\ne l}}
               w(A-i-h+j+l)w(B+i+h-j-l).
          \quad}                                                     \tag{1}
$$

可设 $w(A)w(B)>0$。对 $s=i,h$ 和 $j,l\in B$ 写
$$
  a_j^s=\frac{w(A-s+j)}{w(A)},\quad b_j^s=\frac{w(B+s-j)}{w(B)},
  \qquad d_{jl}=\frac{w(A-i-h+j+l)}{w(A)},\quad
         e_{jl}=\frac{w(B+i+h-j-l)}{w(B)}\quad(j\ne l).
$$
$w^*(S)=w((A\cup B)\setminus S)$ 满足同一三角与单换式，因取补只会互换每个乘积的两个因子。互换 $i,h$ 若有必要，选 $j$ 使
$$
             M=a_j^i b_j^i=\max_{s=i,h;\ z\in B}a_z^s b_z^s >0 .
$$
严格正性由 $A,B$ 的单换式给出。对 $A-i+j,B$ 交换 $h$，再对补权做同样的事，得到 $l,r\in B\setminus\{j\}$ 使
$$
       d_{jl} b_l^h\ge \eta a_j^i,\qquad
       e_{jr} a_r^h\ge \eta b_j^i,\qquad
                         \eta=((k-1) C_k)^{-1}.
$$
若 $l=r$，相乘及 $a_l^h b_l^h\le M$ 即得 $d_{jl}e_{jl}\ge\eta^2$。否则分别在 $A\setminus\{i,h\}$ 上对原权、补权用四标签三角，得到
$$
       d_{jl}a_r^h\le d_{jr}a_l^h+d_{lr}a_j^h,\qquad
       e_{jr}b_l^h\le e_{jl}b_r^h+e_{lr}b_j^h .
$$
若第一式右侧首项至少为左侧的一半，则
$d_{jr}e_{jr} a_l^h b_l^h\ge\eta^2 M/2$。若第二式的首项至少为一半，则
$d_{jl}e_{jl}a_r^h b_r^h\ge\eta^2 M/2$。其余情形有
$d_{lr}e_{lr}a_j^h b_j^h\ge\eta^2 M/4$。用 $M$ 的最大性即得 (1)，包括部分权为零的情形。这里在两排中一起取最大值，因而无须假定两排相同。

## 同号的两根远腿

对任意中性表，给正、负两组各 $k$ 枚标签，分别记作 $A,B$。用 $w(S)$ 表保留 $S$ 中正标签和不在 $S$ 中的负标签后的磁矩平方根。由[四标签式 (1)](../../large-charge/labelexchange.md#三角不等式)有上述全部输入。指定任意两枚正腿 $x,x'$，得
$$
  \boxed{\quad
 C(P)\le C'_k\!
     \max_{\{j,l\}\subset B}
             C(x+x'-j-l)\,C(P\setminus\{x,x',-j,-l\}).
       \quad}                                                       \tag{2}
$$
这里 $P$ 是初始标签表，右边的删除按身份执行，$C'_k=16(k-1)^4 C_k^4$ 即可。负腿可由共轭处理。两表已有共同背景时，保留每份的背景，在其余标签的取补规则上用 (1) 即可。固定有限个标签后这些估计传至任意热力学聚点。
